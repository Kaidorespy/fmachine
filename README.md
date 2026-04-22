# F Machine

Global hotkey profanity automation. Press an F key, get an F-bomb.

![Status](https://img.shields.io/badge/status-95%25-yellow)
![Platform](https://img.shields.io/badge/platform-Windows-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## What It Does

Maps your F keys to profane expressions:

| Key | Expression |
|-----|------------|
| F1 | fuck |
| F2 | shit |
| F3 | goddammit |
| F4 | what the fuck |
| F5 | are you fucking kidding me |
| F6 | for fuck's sake |
| F7 | fucking hell |
| F8 | oh fuck off |
| F9 | jesus fucking christ |
| F10 | fuck this shit |
| F11 | *reserved* |
| F12 | I am mass-producing profanity with a custom automation tool and I'm not sorry |

Runs in the system tray with a tasteful cyan "F" icon.

## Installation

```bash
pip install keyboard pyperclip pystray pillow
python fmachine.pyw
```

Or use the silent launcher:
```
run-fmachine.vbs
```

## Configuration

On first run, creates `~/fmachine.json`:

```json
{
  "keys": {
    "f1": "fuck",
    "f2": "shit",
    ...
  },
  "mode": "clipboard"
}
```

**Modes:**
- `clipboard` - Copies the phrase to clipboard (default)
- `type` - Types the phrase directly

Edit the JSON to customize your expressions.

## Status

**95% Complete**

### What It Needs

Currently all expressions are static. The vision is **categorical/dynamic generation** - each F key would be a *category* that generates varied output:

- F1 (basic): "fuck", "fucking hell", "fuuuck"
- F2 (disappointment): "shit", "well shit", "ah shit here we go again"
- F3 (compound): generates creative multi-word combinations

This would prevent repetition and keep your profanity fresh.

### Known Limitation

Hijacks all F keys (except F11). This may conflict with applications that use F keys for actual functions. Consider binding to Ctrl+F or Shift+F combos instead.

## Why

Sometimes you need to express yourself efficiently. F Machine respects your time.

## Requirements

- Windows
- Python 3.8+
- `keyboard`
- `pyperclip`
- `pystray`
- `pillow`

## License

MIT - Express yourself freely.
