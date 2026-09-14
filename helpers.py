from sound import silence, tone, load_file
import numpy as np
from mapping import encode_conversion, decode_conversion

def text_to_morse(text):
    text = text.upper()
    morse = ""
    for char in text:
        morse += encode_conversion[char] + " "
    return morse

def morse_to_text(morse):
    morse_words = morse.strip().split(" ")
    output = ""
    for char_code in morse_words:
        output += decode_conversion[char_code]
    return output

def morse_to_audio(morse, unit_length):
    audio = []

    symbols = morse.split(" ")

    for symbol in symbols:
        if symbol == "/":
            audio.append(silence(4 * unit_length))
        else:
            for char in symbol:
                if char == ".":
                    audio.append(tone(1 * unit_length))
                else:
                    audio.append(tone(3 * unit_length))
                audio.append(silence(1 * unit_length))
            audio.append(silence(2 * unit_length))

    return np.concatenate(audio)

def audio_to_morse(file_name, unit_length=None):
    sample_rate, audio = load_file(file_name)

    window_duration = 0.005
    window_size = int(sample_rate * window_duration)

    states = []

    for i in range(0, len(audio), window_size):
        samples = audio[i:i + window_size]

        total = 0
        for sample in samples:
            total += abs(int(sample))

        if total > 0:
            states.append(1)
        else:
            states.append(0)

    runs = []

    current_state = states[0]
    length = 1

    for state in states[1:]:
        if state == current_state:
            length += 1
        else:
            runs.append((current_state, length))
            current_state = state
            length = 1

    runs.append((current_state, length))

    durations = [
        length * window_duration
        for state, length in runs
    ]

    if unit_length is None:
        unit_length = min(durations)

    morse = ""

    for state, length in runs:
        duration = length * window_duration
        units = round(duration / unit_length)

        if state == 1:
            if units <= 1:
                morse += "."
            else:
                morse += "-"
        else:
            if units >= 7:
                morse += " / "
            elif units >= 3:
                morse += " "

    return morse