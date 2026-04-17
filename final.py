import sys
import wave
import struct


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} input.wav")
        return

    filename = sys.argv[1]

    try:
        with wave.open(filename, 'rb') as wav_file:
            num_channels = wav_file.getnchannels()
            sample_rate = wav_file.getframerate()
            sampwidth = wav_file.getsampwidth()
            num_frames = wav_file.getnframes()

            if sampwidth != 2:
                print("Only 16-bit WAV supported")
                return

            print(f"Channels: {num_channels}")
            print(f"Sample Rate: {sample_rate} Hz")
            print(f"Bits: {sampwidth * 8}")

            frames = wav_file.readframes(num_frames)
            total_samples = num_frames * num_channels

            samples = struct.unpack('<' + 'h' * total_samples, frames)

            peak = 0.0
            peak_index = 0

            for i, sample in enumerate(samples):
                value = sample / 32768.0
                abs_val = abs(value)

                if abs_val > peak:
                    peak = abs_val
                    peak_index = i

            peak_time = peak_index / (sample_rate * num_channels)

            print(f"Peak amplitude: {peak}")
            print(f"Peak occurs at: {peak_time:.6f} seconds")
