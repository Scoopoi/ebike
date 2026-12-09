/*  E-bike kit controller  -  ESP32 DevKit (classic ESP32, 30/38 pin)
    Arduino IDE: board "ESP32 Dev Module". Libraries: OneWire, DallasTemperature (Library Manager).
    BLE uses the BLE library built into the ESP32 core (works on core 2.x and 3.x).

    Modes
      NO THROTTLE: everything is pedal controlled. The assist knob sets how much help you get.
      NORMAL (always at boot): pedal assist, max 250 W, fades out 23 -> 25 km/h.
      TURBO  (red covered switch, PRIVATE LAND ONLY): pedal assist with full power (knob = 0..25 A), no speed limit.
               1 s soft ramp. Switch must be OFF at power-up, then flipped ON, before Turbo works.
    Safety
      Brakes: hardware cut on the gate driver (diodes) + software cut here.
      Heatsink: derate from 80 C, off at 100 C.  Battery: derate under 33 V, off at 32 V (16 V per Makita pack:
               Makita packs do not stop by themselves, the tool must). Use 4 packs with the SAME charge.
      Motor heat: Turbo may go over the motor's 14 A rating for about 1 minute, then it is held at 14 A
               until the motor has cooled (estimate, no sensor).
      Watchdog: if the code freezes for 1 s the ESP32 restarts (PWM pin goes low = motor off).
      Lost sensor / signal faults -> motor off.
*/
#include <Arduino.h>
#include <OneWire.h>
#include <DallasTemperature.h>
#include <Preferences.h>
#include <BLEDevice.h>
#include <BLEServer.h>
#include <BLE2902.h>
#include <esp_task_wdt.h>

// ---------------- pins (see wiring diagram) ----------------
const int PIN_PWM      = 25;  // -> 1k -> TC4420 IN (brake diodes also pull this low)
const int PIN_POT      = 35;  // assist knob (Bourns 6639S), 3.3 V
const int PIN_CURRENT  = 32;  // INA181A2 out (shunt 2 mOhm, gain 50 -> 0.1 V/A)
const int PIN_BATT     = 33;  // battery divider 100k / 6.8k
const int PIN_LIGHT    = 36;  // light sensor (LDR to 3.3 V, 10k to GND)
const int PIN_PAS      = 27;  // PAS hall, 12 magnets
const int PIN_SPEED    = 26;  // wheel magnet hall
const int PIN_BRAKE_L  = 14;  // brake sensor, LOW = braking
const int PIN_BRAKE_R  = 13;  // brake sensor, LOW = braking
const int PIN_TURBO    = 19;  // red switch to GND, ON = LOW
const int PIN_TEMP     = 4;   // DS18B20 (4.7k pull-up)
const int PIN_WHITE    = 23;  // MOSFET -> 2 white light pods + front light (12 V, front via plug pins 8/3)
const int PIN_TAIL     = 18;  // MOSFET -> red tail strip (12 V)
const int PIN_TURBO_LED= 21;  // LED in the red switch
const int PIN_STATUS   = 22;  // status LED in the top panel: on = ready, slow blink = low battery / derating, fast blink = fault

// ---------------- settings ----------------
const float WHEEL_MM_DEFAULT = 2136;   // 700x28C. Change in the app.
const int   PAS_MAGNETS  = 12;
const float NORMAL_W     = 250;        // legal limit (pedelec)
const float LIMIT_KMH    = 25;         // assist off at 25
const float FADE_KMH     = 23;         // starts fading here
const float MAX_A        = 25;         // Turbo battery current limit (IRFB4110 + 30 A fuse)
const float MOTOR_R      = 0.35;       // ohm, MY1016 (rough). Limits launch current
const float MOTOR_MAX_A  = 35;         // motor current limit at start
const float ADC_V_PER_A  = 0.1;        // 2 mOhm * 50
const float BATT_DIV     = (100.0 + 6.8) / 6.8;
const float V_FULL = 42.0, V_EMPTY = 32.0, V_DERATE = 33.0;   // 2 Makita packs in series: 16 V each = 3.2 V per cell
const float T_DERATE = 80, T_OFF = 100;
const float MOTOR_RATED_A = 14;       // MY1016 36 V 350 W rated current
const float MOTOR_HEAT_MAX = (25.0 * 25.0 - MOTOR_RATED_A * MOTOR_RATED_A) * 60;  // ~1 min at 25 A over the rating (A^2*s)
const int   WHITE_PWM = 150;          // light pods: 1 W LED + 22 ohm at 12 V is 0.4 A / 3.5 W in the resistor at full.
                                      // 150/255 = ~0.24 A average, ~2 W in the 3 W resistor. Do not raise.
const int   PWM_FREQ = 20000, PWM_BITS = 10, PWM_MAX = (1 << PWM_BITS) - 1;

// ---------------- state ----------------
volatile uint32_t pasLast = 0, pasPeriod = 0, pasCount = 0;
volatile uint32_t spdLast = 0, spdPeriod = 0, wheelRevs = 0;
volatile uint16_t wheelEvt1024 = 0, crankEvt1024 = 0;
float wheelMm = WHEEL_MM_DEFAULT;
float speedKmh = 0, cadence = 0, battV = 40, amps = 0, watts = 0, tempC = 25, assist = 0, duty = 0;
float prevSpeed = 0, maxSpeed = 0, rideWh = 0;
bool  walking = false, tempOk = false, motorHot = false;
float motorHeat = 0;
bool  turbo = false, turboArmed = false, braking = false, lightsOn = false, brakeLight = false, derating = false, lowBatt = false;
float turboRamp = 0;
uint32_t odoM = 0, tripM = 0, lastSaveOdo = 0;
uint32_t brakeStart = 0; bool brakeWas = false;
OneWire ow(PIN_TEMP); DallasTemperature ds(&ow);
Preferences prefs;

// ---------------- interrupts ----------------
void IRAM_ATTR isrPas() {
  uint32_t t = millis(); if (t - pasLast < 8) return;  // debounce
  pasPeriod = t - pasLast; pasLast = t; pasCount++;
  if (pasCount % PAS_MAGNETS == 0) crankEvt1024 = (uint16_t)(t * 1024 / 1000);
}
void IRAM_ATTR isrSpeed() {
  uint32_t t = millis(); if (t - spdLast < 40) return;  // > 190 km/h impossible = noise
  spdPeriod = t - spdLast; spdLast = t; wheelRevs++; wheelEvt1024 = (uint16_t)(t * 1024 / 1000);
}

// ---------------- PWM helpers (core 2.x and 3.x) ----------------
void pwmSetup(int pin, int ch, int freq, int bits) {
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcAttach(pin, freq, bits);
#else
  ledcSetup(ch, freq, bits); ledcAttachPin(pin, ch);
#endif
}
void pwmWrite(int pin, int ch, int v) {
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcWrite(pin, v);
#else
  ledcWrite(ch, v);
#endif
}
float readV(int pin) { return analogReadMilliVolts(pin) / 1000.0; }

// ---------------- BLE ----------------
// 1) Standard Cycling Speed & Cadence (0x1816) so normal bike apps see speed/cadence.
// 2) Own service for the tracking app.
#define SVC_EBIKE  "6e6b0001-7e5a-4c1e-9b8a-5b1d0e0b1e01"
#define CHR_TELEM  "6e6b0002-7e5a-4c1e-9b8a-5b1d0e0b1e01"   // notify, 22 bytes, 4x per second
#define CHR_CMD    "6e6b0003-7e5a-4c1e-9b8a-5b1d0e0b1e01"   // write: 0x01 = reset trip, 0x02 lo hi = wheel mm
BLECharacteristic *cCsc, *cTelem; bool bleConn = false;

class SrvCb : public BLEServerCallbacks {
  void onConnect(BLEServer*) override { bleConn = true; }
  void onDisconnect(BLEServer* s) override { bleConn = false; s->getAdvertising()->start(); }
};
class CmdCb : public BLECharacteristicCallbacks {
  void onWrite(BLECharacteristic* c) override {
    auto v = c->getValue();              // String (core 3.x) or std::string (core 2.x)
    if (v.length() < 1) return;
    uint8_t cmd = (uint8_t)v[0];
    if (cmd == 0x01) { tripM = 0; maxSpeed = 0; rideWh = 0; }
    if (cmd == 0x02 && v.length() >= 3) {
      uint16_t mm = (uint8_t)v[1] | ((uint8_t)v[2] << 8);
      if (mm > 1000 && mm < 3000) { wheelMm = mm; prefs.putFloat("wheel", wheelMm); }
    }
    // NOTE: Turbo can NOT be turned on from the phone. Only the red switch.
  }
};

void bleSetup() {
  BLEDevice::init("E-Bike Scoopi");
  BLEServer* s = BLEDevice::createServer(); s->setCallbacks(new SrvCb());
  BLEService* csc = s->createService(BLEUUID((uint16_t)0x1816));
  cCsc = csc->createCharacteristic(BLEUUID((uint16_t)0x2A5B), BLECharacteristic::PROPERTY_NOTIFY); cCsc->addDescriptor(new BLE2902());
  BLECharacteristic* feat = csc->createCharacteristic(BLEUUID((uint16_t)0x2A5C), BLECharacteristic::PROPERTY_READ);
  uint16_t f = 0x0003; feat->setValue((uint8_t*)&f, 2);  // wheel + crank data
  csc->start();
  BLEService* eb = s->createService(SVC_EBIKE);
  cTelem = eb->createCharacteristic(CHR_TELEM, BLECharacteristic::PROPERTY_NOTIFY | BLECharacteristic::PROPERTY_READ); cTelem->addDescriptor(new BLE2902());
  BLECharacteristic* cmd = eb->createCharacteristic(CHR_CMD, BLECharacteristic::PROPERTY_WRITE); cmd->setCallbacks(new CmdCb());
  eb->start();
  BLEAdvertising* a = BLEDevice::getAdvertising(); a->addServiceUUID(BLEUUID((uint16_t)0x1816)); a->addServiceUUID(SVC_EBIKE); a->setScanResponse(true); a->start();
}

void bleSend() {
  if (!bleConn) return;
  // CSC measurement: flags, wheel revs (u32), wheel event (u16), crank revs (u16), crank event (u16)
  uint8_t m[11]; uint32_t wr = wheelRevs; uint16_t we = wheelEvt1024, cr = pasCount / PAS_MAGNETS, ce = crankEvt1024;
  m[0] = 0x03; memcpy(m + 1, &wr, 4); memcpy(m + 5, &we, 2); memcpy(m + 7, &cr, 2); memcpy(m + 9, &ce, 2);
  cCsc->setValue(m, 11); cCsc->notify();
  // own telemetry, little-endian, 22 bytes
  uint8_t t[22]; int i = 0;
  auto u16 = [&](uint16_t v) { memcpy(t + i, &v, 2); i += 2; };
  auto u32 = [&](uint32_t v) { memcpy(t + i, &v, 4); i += 4; };
  u16(speedKmh * 100); u16(battV * 100); u16((int16_t)(amps * 100)); u16((uint16_t)max(0.0f, watts));
  t[i++] = turbo ? 1 : (walking ? 2 : 0); t[i++] = (uint8_t)(assist * 100); t[i++] = (uint8_t)min(255.0f, cadence);
  t[i++] = (int8_t)tempC;
  t[i++] = (braking ? 1 : 0) | (lightsOn ? 2 : 0) | (cadence > 5 ? 4 : 0) | (derating ? 8 : 0) | (lowBatt ? 16 : 0) | (turbo ? 32 : 0);
  t[i++] = (uint8_t)constrain((battV - V_EMPTY) / (V_FULL - V_EMPTY) * 100, 0, 100);
  u32(odoM); u32(tripM);
  cTelem->setValue(t, 22); cTelem->notify();
}

// ---------------- setup ----------------
void setup() {
  Serial.begin(115200);
  pinMode(PIN_PWM, OUTPUT); digitalWrite(PIN_PWM, LOW);
  pwmSetup(PIN_PWM, 0, PWM_FREQ, PWM_BITS); pwmWrite(PIN_PWM, 0, 0);
  pwmSetup(PIN_WHITE, 1, 1000, 8); pwmSetup(PIN_TAIL, 2, 1000, 8);
  pinMode(PIN_TURBO_LED, OUTPUT); pinMode(PIN_STATUS, OUTPUT);
  pinMode(PIN_PAS, INPUT_PULLUP); pinMode(PIN_SPEED, INPUT_PULLUP);
  pinMode(PIN_BRAKE_L, INPUT_PULLUP); pinMode(PIN_BRAKE_R, INPUT_PULLUP); pinMode(PIN_TURBO, INPUT_PULLUP);
  analogReadResolution(12);
  attachInterrupt(digitalPinToInterrupt(PIN_PAS), isrPas, FALLING);
  attachInterrupt(digitalPinToInterrupt(PIN_SPEED), isrSpeed, FALLING);
  ds.begin(); ds.setWaitForConversion(false); ds.requestTemperatures();
  prefs.begin("ebike", false); odoM = prefs.getUInt("odo", 0); wheelMm = prefs.getFloat("wheel", WHEEL_MM_DEFAULT); lastSaveOdo = odoM;
  turboArmed = digitalRead(PIN_TURBO) == HIGH;  // switch must start OFF
  bleSetup();
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  esp_task_wdt_config_t wdc = { .timeout_ms = 1000, .idle_core_mask = 0, .trigger_panic = true };
  esp_task_wdt_reconfigure(&wdc);
#else
  esp_task_wdt_init(1, true);
#endif
  esp_task_wdt_add(NULL);   // watch this loop
  Serial.println("E-bike ready. Mode: NORMAL");
}

// ---------------- main loop: 100 Hz ----------------
void loop() {
  static uint32_t tLast = 0, tBle = 0, tTemp = 0, tPrint = 0; static float iInt = 0; static uint32_t lastRevs = 0;
  esp_task_wdt_reset();
  uint32_t now = millis(); if (now - tLast < 10) return; float dt = (now - tLast) / 1000.0; tLast = now;

  // --- sensors ---
  noInterrupts(); uint32_t sp = spdPeriod, sl = spdLast, pp = pasPeriod, pl = pasLast, revs = wheelRevs; interrupts();
  speedKmh = (sp > 0 && now - sl < 2500) ? (wheelMm / 1000.0) / (sp / 1000.0) * 3.6 : 0;
  if (sp > 0 && now - sl > sp * 1.5 && now - sl < 2500) speedKmh = min(speedKmh, (float)((wheelMm / 1000.0) / ((now - sl) / 1000.0) * 3.6)); // slowing down
  cadence = (pp > 0 && now - pl < 400) ? 60000.0 / (pp * PAS_MAGNETS) : 0;
  bool pedalling = cadence > 15;
  battV = battV * 0.9 + readV(PIN_BATT) * BATT_DIV * 0.1;
  amps  = amps * 0.7 + (readV(PIN_CURRENT) / ADC_V_PER_A) * 0.3;
  watts = battV * amps;
  float pot = readV(PIN_POT) / 3.3; assist = pot < 0.05 ? 0 : constrain((pot - 0.05) / 0.9, 0, 1);  // dead zone = off
  braking = digitalRead(PIN_BRAKE_L) == LOW || digitalRead(PIN_BRAKE_R) == LOW;
  if (now - tTemp > 1000) { float t = ds.getTempCByIndex(0); tempOk = t > -50 && t < 150; if (tempOk) tempC = t; ds.requestTemperatures(); tTemp = now; }

  // distance
  if (revs != lastRevs) { float m = (revs - lastRevs) * wheelMm / 1000.0; static float acc = 0; acc += m; uint32_t whole = (uint32_t)acc; odoM += whole; tripM += whole; acc -= whole; lastRevs = revs; }
  if (speedKmh < 1 && odoM - lastSaveOdo >= 100) { prefs.putUInt("odo", odoM); lastSaveOdo = odoM; }  // save when stopped
  maxSpeed = max(maxSpeed, speedKmh); if (watts > 0) rideWh += watts * dt / 3600;

  // --- Turbo switch (must be flipped off -> on after boot) ---
  bool sw = digitalRead(PIN_TURBO) == LOW;
  if (!sw) turboArmed = true;
  turbo = sw && turboArmed;
  turboRamp = constrain(turboRamp + (turbo ? dt : -dt * 2), 0, 1);   // 1 s in, 0.5 s out
  digitalWrite(PIN_TURBO_LED, turbo ? HIGH : LOW);

  // --- target current ---
  float target = 0;
  float normalA = 0; walking = false;
  if (pedalling) {
    float fade = speedKmh < FADE_KMH ? 1 : constrain((LIMIT_KMH - speedKmh) / (LIMIT_KMH - FADE_KMH), 0, 1);
    normalA = assist * NORMAL_W / max(battV, 28.0f) * fade;
  }
  float turboA = pedalling ? assist * MAX_A : 0;   // Turbo: still pedal controlled, knob sets the power
  target = normalA * (1 - turboRamp) + turboA * turboRamp;

  // --- limits ---
  derating = false;
  if (tempC > T_DERATE) { target *= constrain((T_OFF - tempC) / (T_OFF - T_DERATE), 0, 1); derating = true; }
  lowBatt = battV < V_DERATE;
  if (lowBatt) { target *= constrain((battV - V_EMPTY) / (V_DERATE - V_EMPTY), 0, 1); derating = true; }
  // motor heat estimate: motor current = battery current / duty
  float motorA = duty > 0.05 ? amps / duty : amps;
  motorHeat = constrain(motorHeat + (motorA * motorA - MOTOR_RATED_A * MOTOR_RATED_A) * dt, 0, MOTOR_HEAT_MAX * 1.2);
  if (motorHeat > MOTOR_HEAT_MAX) motorHot = true; else if (motorHeat < MOTOR_HEAT_MAX * 0.5) motorHot = false;
  if (motorHot) { target = min(target, MOTOR_RATED_A); derating = true; }   // hold the motor at its rating
  if (!tempOk) target = min(target, 8.0f);    // no heatsink sensor -> gentle only
  if (braking) target = 0;
  if (!turbo && speedKmh >= LIMIT_KMH) target = 0;

  // --- current controller (PI on duty) ---
  // amps = BATTERY current (INA181 output has a 10k/1uF RC filter). Motor current = battery current / duty.
  if (target < 0.2) { duty = 0; iInt = 0; }
  else {
    float ff = constrain(speedKmh / (31.0 * battV / 42.0), 0, 0.95);     // back-EMF: full duty = ~31 km/h at 42 V
    float err = target - amps; iInt = constrain(iInt + err * dt * 0.05, -0.3, 0.6);
    duty = ff + err * 0.01 + iInt;
    float motorLimA = motorHot ? MOTOR_RATED_A : MOTOR_MAX_A;
    duty = min(duty, ff + motorLimA * MOTOR_R / max(battV, 28.0f));      // never more than 35 A in the motor (launch), 14 A when hot
    duty = constrain(duty, 0, 0.97);
    if (amps > MAX_A * 1.2) { duty *= 0.5; iInt = 0; }                   // hard over-current
  }
  pwmWrite(PIN_PWM, 0, braking ? 0 : (int)(duty * PWM_MAX));

  // --- lights ---
  float lux = readV(PIN_LIGHT);                 // high = bright
  if (lux < 0.6) lightsOn = true; else if (lux > 0.9) lightsOn = false;   // hysteresis
  pwmWrite(PIN_WHITE, 1, lightsOn ? WHITE_PWM : 0);
  static uint32_t tDec = 0; static float decel = 0;   // slowing rate over 0.5 s (wheel sensor is too jumpy for less)
  if (now - tDec >= 500) { decel = (prevSpeed - speedKmh) / ((now - tDec) / 1000.0); prevSpeed = speedKmh; tDec = now; }
  static uint32_t decelUntil = 0; if (decel > 6) decelUntil = now + 600;   // hard slowing without lever = also brake light
  brakeLight = braking || now < decelUntil;
  if (brakeLight && !brakeWas) brakeStart = now;
  brakeWas = brakeLight;
  int tail = 70;                                // always on, dim
  if (brakeLight) tail = (now - brakeStart < 450 && (now / 75) % 2) ? 0 : 255;   // 3 quick flashes, then solid
  pwmWrite(PIN_TAIL, 2, tail);

  // --- status LED ---
  bool fault = !tempOk || tempC >= T_OFF || battV < V_EMPTY;
  bool st = fault ? (now / 125) % 2 : (derating ? (now / 500) % 2 : true);
  digitalWrite(PIN_STATUS, st ? HIGH : LOW);

  // --- BLE + serial ---
  if (now - tBle > 250) { bleSend(); tBle = now; }
  if (now - tPrint > 1000) {
    Serial.printf("%s  %.1f km/h  cad %.0f  %.1f V  %.1f A  %.0f W  assist %.0f%%  %.0f C  duty %.2f%s%s\n",
      turbo ? "TURBO " : "NORMAL", speedKmh, cadence, battV, amps, watts, assist * 100, tempC, duty, braking ? "  BRAKE" : "", lightsOn ? "  LIGHTS" : "");
    tPrint = now;
  }
}
