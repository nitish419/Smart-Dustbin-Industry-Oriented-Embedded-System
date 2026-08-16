#include <Arduino.h>
#include <Servo.h>

// --- Pin Definitions ---
const int trigPinHand = 2; // External Sensor (Hand detection)
const int echoPinHand = 3;

const int trigPinBin = 4;  // Internal Sensor (Waste level)
const int echoPinBin = 5;

const int greenLED = 6;
const int redLED = 7;
const int buzzer = 8;
const int servoPin = 9;

// --- System Variables ---
Servo lidServo;
const int binDepth = 30;      // Total depth of the dustbin in cm
const int handThreshold = 20; // Distance in cm to trigger lid
const int fullThreshold = 90; // Percentage at which bin is full

// --- Function Prototypes ---
long measureDistance(int trig, int echo);
void openLid();
int calculateFillPercentage(long distance);
void handleAlerts(int percentage);

void setup() {
  Serial.begin(9600);
  
  // Initialize Pins
  pinMode(trigPinHand, OUTPUT);
  pinMode(echoPinHand, INPUT);
  
  pinMode(trigPinBin, OUTPUT);
  pinMode(echoPinBin, INPUT);
  
  pinMode(greenLED, OUTPUT);
  pinMode(redLED, OUTPUT);
  pinMode(buzzer, OUTPUT);
  
  // Initialize Servo
  lidServo.attach(servoPin);
  lidServo.write(0); // Ensure lid is closed on startup
  
  Serial.println("Smart Dustbin System Initialized.");
}

void loop() {
  // 1. Check if a hand is near
  long handDist = measureDistance(trigPinHand, echoPinHand);
  
  if (handDist > 0 && handDist < handThreshold) {
    openLid();
  }
  
  // 2. Check the waste level
  long wasteDist = measureDistance(trigPinBin, echoPinBin);
  int fillPercentage = calculateFillPercentage(wasteDist);
  
  // 3. Handle Alerts
  handleAlerts(fillPercentage);
  
  delay(200); // Small delay for stability
}

// --- Helper Functions ---

long measureDistance(int trig, int echo) {
  digitalWrite(trig, LOW);
  delayMicroseconds(2);
  digitalWrite(trig, HIGH);
  delayMicroseconds(10);
  digitalWrite(trig, LOW);
  
  long duration = pulseIn(echo, HIGH, 30000); // 30ms timeout
  if (duration == 0) return -1; // Out of range
  
  long distance = duration * 0.034 / 2;
  return distance;
}

void openLid() {
  Serial.println("Hand detected. Opening lid...");
  lidServo.write(90); // Open position
  delay(3000);        // Keep open for 3 seconds
  lidServo.write(0);  // Close position
  Serial.println("Lid closed.");
}

int calculateFillPercentage(long distance) {
  if (distance > binDepth) distance = binDepth;
  if (distance < 0) return 0;
  
  int fillLevel = binDepth - distance;
  int percentage = (fillLevel * 100) / binDepth;
  return percentage;
}

void handleAlerts(int percentage) {
  Serial.print("Bin Fill Level: ");
  Serial.print(percentage);
  Serial.println("%");

  if (percentage >= fullThreshold) {
    digitalWrite(redLED, HIGH);
    digitalWrite(greenLED, LOW);
    digitalWrite(buzzer, HIGH);
  } else {
    digitalWrite(redLED, LOW);
    digitalWrite(greenLED, HIGH);
    digitalWrite(buzzer, LOW);
  }
}