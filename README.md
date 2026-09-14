# Morse Codec

This is a simple Python project which can run in the CLI, which:
- encodes text into morse into audio files
- decodes audio files into morse into text

## How it works

Morse Codec converts each character into its corresponding Morse code representation.

The Morse code is then converted into a 700 Hz audio signal using Morse timing:
- a dot is 1 unit
- a dash is 3 units
- the gap between symbols is 1 unit
- the gap between letters is 3 units
- a 7 unit gap is used to represent the end of a sentence

By default, one unit is 0.1 seconds, although a different unit length can be specified when encoding.

When decoding, the audio is analysed to determine which sections contain a tone and which contain silence. The unit length is inferred from the durations of these sections. The lengths of consecutive tones and silences are then used to reconstruct the Morse code and convert it back into text.

## Usage

```bash
pip install -r requirements.txt
```

### Encoding

Encode text into a WAV file:
```
python main.py encode "HELLO" hello.wav
```

Encode text into a WAV file with a specific unit length:
```
python main.py encode "HELLO" hello.wav --unit-length 0.2
```

### Decoding
Decode a WAV file:
```
python main.py decode hello.wav
```