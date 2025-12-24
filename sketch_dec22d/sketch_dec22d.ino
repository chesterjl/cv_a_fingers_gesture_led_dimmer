#include <cvzone.h>

SerialData serialData;

int redPin = 11;

int valsRec[3];
void setup() {
  // put your setup code here, to run once:
  serialData.begin();
  pinMode(redPin, OUTPUT);

}

void loop() {
  serialData.Get(valsRec);
  analogWrite(redPin, valsRec[0]);

}
