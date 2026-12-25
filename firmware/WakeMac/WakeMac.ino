#include <Keyboard.h>

const uint8_t BUTTON = 2;   // switch between pin 2 and GND

void setup() {
  pinMode(BUTTON, INPUT_PULLUP);
  Keyboard.begin();
}

void loop() {
  if (digitalRead(BUTTON) == LOW) {
    // The first tap may only wake the USB bus, so tap more than once.
    for (uint8_t i = 0; i < 3; i++) {
      Keyboard.press(KEY_F13);
      delay(50);
      Keyboard.releaseAll();
      delay(400);
    }
    while (digitalRead(BUTTON) == LOW) delay(10);
    delay(30);              // debounce release
  }
}
