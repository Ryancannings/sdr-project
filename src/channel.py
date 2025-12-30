import numpy as np

class AWGNChannel:
    """Adds noise to simulate a real communication channel"""
    
    def __init__(self, snr_db):
        """
        Parameters:
        - snr_db: Signal-to-Noise Ratio in decibels (dB)
                  Higher SNR = cleaner signal, less noise
                  Lower SNR = noisier signal, more errors
        """
        self.snr_db = snr_db

    def add_noise(self, signal):
        """
        Add Gaussian noise to the signal
        
        Parameters:
        - signal: the clean modulated signal
        
        Returns:
        - noisy_signal: signal with added noise
        """
        # Step 1: Calculate signal power
        signal_power = np.mean(signal**2)

        # Step 2: Convert SNR from dB to linear scale
        snr_linear = 10**(self.snr_db / 10)
        
        # Step 3: Calculate required noise power
        noise_power = signal_power / snr_linear

        # Step 4: Generate Gaussian noise with the calculated power
        noise = np.sqrt(noise_power) * np.random.randn(len(signal))
        
        # Step 5: Add noise to signal
        noisy_signal = signal + noise
        
        return noisy_signal