# Boot splash screen

At power-on the OLED shows `Close_loop/src/Hardware/splash.h` (128x64, 1 bit)
for `SPLASH_TIME_MS` milliseconds (default 2000, defined in `User/main.c`;
set it to 0 to disable the splash).

## Use your own image

From the `firmware/S42BV1.0` folder (needs Python and `pip install pillow`):

```
python buildroot/scripts/make_splash.py path/to/logo.png --preview preview.png
```

- The image is scaled to fit 128x64 and centred; light pixels are lit.
- `--invert` for a dark logo on a white background.
- `--threshold 100` (0-255) to make thin lines thicker/thinner.
- `--dither` for photos.

Check `preview.png`, then rebuild and upload the firmware.

`splash_default.png` is the default image; `gen_splash.py` is the script that
drew it.
