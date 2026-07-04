import numpy as np
from src.aes_helper import aes_sbox_intermediate, hamming_weight

import numpy as np
def compute_snr_all_bytes(traces, plaintexts, key, sample_range=(0, 3000)):
    start, end = sample_range
    traces_window = traces[:, start:end]
    num_samples = traces_window.shape[1]
    all_snrs = np.zeros((16, num_samples))

    for b in range(16):
       
        key_byte = key[b]
        intermediate = aes_sbox_intermediate(plaintexts, key_byte, b)
        hw = hamming_weight(intermediate).astype(int)

        groups = [[] for _ in range(9)]
        for i in range(len(traces_window)):
            groups[hw[i]].append(traces_window[i])

        mean_traces = []
        noise = np.zeros(num_samples)
        count_valid_noise = 0  

        for group in groups:
            if len(group) == 0:
                mean_traces.append(np.zeros(num_samples))
            else:
                group_array = np.array(group)
                mean_traces.append(np.mean(group_array, axis=0))
                
                # Only add to noise if we have at least 2 traces
                if len(group) > 1:
                    noise += np.var(group_array, axis=0)
                    count_valid_noise += 1

        mean_traces = np.array(mean_traces)
        signal = np.var(mean_traces, axis=0)

        # Average the noise only by the groups that actually had variance
        if count_valid_noise > 0:
            noise = noise / count_valid_noise
        
        # Increase epsilon slightly to 1e-6 
        snr = signal / (noise + 1e-6)
        all_snrs[b] = snr
        
        print(f"Byte {b} analyzed. Max SNR: {np.max(snr):.2f}")

    return all_snrs