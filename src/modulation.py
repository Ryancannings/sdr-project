import numpy as np

class BPSKModulator:
    """Converts bits to BPSK signal"""
    
    def __init__(self, carrier_freq, sample_rate, symbol_rate):
        """
        Parameters:
        - carrier_freq: the frequency of the sine wave
        - sample_rate: the amount of samples per second 
        - symbol_rate: the amount of symbols per second
        """
        self.fc = carrier_freq
        self.fs = sample_rate
        self.symbol_rate = symbol_rate

        # Measures the amount of samples in one symbol
        self.samples_per_symbol = int(sample_rate / symbol_rate)

    def modulate(self, bits):
        """
        Convert bits to BPSK signal
        
        Parameters:
        - bits: array of 0s and 1s (e.g., [0, 1, 1, 0, 1])
        
        Returns:
        - signal: the modulated waveform
        - t: time vector
        """
        # Step 1: Convert bits to symbols
        # Bit 0 → symbol -1, Bit 1 → symbol +1
        symbols = 2 * np.array(bits) - 1
        
        # Step 2: Upsample symbols (repeat each symbol for samples_per_symbol duration)
        upsampled = np.repeat(symbols, self.samples_per_symbol)
        
        # Step 3: Generate time vector
        t = np.arange(len(upsampled)) / self.fs
        
        # Step 4: Generate carrier wave
        carrier = np.cos(2 * np.pi * self.fc * t)
        
        # Step 5: Modulate - multiply upsampled symbols by carrier
        signal = upsampled * carrier
        
        return signal, t
        