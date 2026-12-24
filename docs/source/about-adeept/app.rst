.. _app_download:

################################################################
APP
################################################################

The mobile app connects a phone to the Wi-Fi enabled Adeept kits: driving and
arm control, the camera view, and first-run network setup.

Download
================================================================

.. Replace the REPLACE_... ids below with the real store entries, and swap each
   QR placeholder for the store QR image, once that release is live.

.. list-table::
   :header-rows: 1
   :width: 90%
   :align: center
   :widths: 3 7 4
   :class: table-line

   * -  Platform
     -  Download
     -  QR code
   * -  **Android**
     -  `Google Play <https://play.google.com/store/apps/details?id=REPLACE_ANDROID_PACKAGE>`__
     -  *added with the release*
   * -  **iOS**
     -  `App Store <https://apps.apple.com/app/idREPLACE_APPLE_APP_ID>`__
     -  *added with the release*

Which kits use the app
================================================================

.. list-table::
   :header-rows: 1
   :width: 90%
   :align: center
   :widths: 5 9
   :class: table-line

   * -  Kit family
     -  Control from the phone
   * -  Raspberry Pi robots (``ADR…``)
     -  Yes — join the robot's own Wi-Fi hotspot, then open the app
   * -  ESP32 robots
     -  Yes
   * -  Arduino kits (``ADA…``)
     -  No — these are programmed over USB from the Arduino IDE

If the app cannot find the robot
================================================================

* Make sure the phone is joined to the **robot's own Wi-Fi hotspot**, not to
  your home network.
* Give the robot a few seconds after power-on: the hotspot only appears once
  its service has started.
* If the connection still fails, take a photo of the app screen and send it to
  support@adeept.com with the SKU of your kit.
