from __future__ import print_function, division 
import numpy as np 
 
# Moved utility functions outside the class 
def letter_to_array(letter): 
    ''' Convert a letter to a numpy array ''' 
    # Determine the maximum width of the letters for consistent array shape 
    max_width = max(len(row_str) for row_str in letter) 
    shape = len(letter), max_width 
    Z = np.zeros(shape, dtype=int) 
    for row_idx, row_str in enumerate(letter): 
        for column_idx in range(len(row_str)):  # Iterate only up to the length of the current row_str 
            if row_str[column_idx] == '#': 
                Z[row_idx][column_idx] = 1 
    return Z 
def print_letter(Z): 
    ''' Print an array as if it was a letter ''' 
    for row in range(Z.shape[0]): 
        for col in range(Z.shape[1]): 
            if Z[row, col]: 
                print('#', end="") 
            else: 
                print(' ', end="") 
        print() 
 
class ART: 
    def __init__(self, n=5, m=10, rho=0.5): 
        self.F1 = np.ones(n) 
        self.F2 = np.ones(m) 
        self.Wf = np.random.random((m, n)) 
        self.Wb = np.random.random((n, m)) 
        self.rho = rho 
        self.active = 0 
 
    def learn(self, X): 
        ''' Learn input X ''' 
        # Ensure X is of the correct input size (self.F1.size) 
        # Pad or truncate X if necessary
        processed_X = np.zeros(self.F1.size)
        processed_X[:min(len(X), self.F1.size)] = X[:min(len(X), self.F1.size)] 
        X = processed_X 
 
        self.F2[...] = np.dot(self.Wf, X) 
        I = np.argsort(self.F2[:self.active].ravel())[::-1] 
        for i in I: 
            # Handle division by zero if X.sum() is 0 (e.g., all zeros input) 
            if X.sum() == 0: 
                d = 0 
            else: 
                d = (self.Wb[:, i] * X).sum() / X.sum() 
 
            if d >= self.rho: 
                self.Wb[:, i] *= X 
                self.Wf[i, :] = self.Wb[:, i] / (0.5 + self.Wb[:, i].sum()) 
                return self.Wb[:, i], i 
        if self.active < self.F2.size: 
            i = self.active 
            self.Wb[:, i] *= X 
            self.Wf[i, :] = self.Wb[:, i] / (0.5 + self.Wb[:, i].sum()) 
            self.active += 1 
            return self.Wb[:, i], i 
        return None, None 
 
if __name__ == '__main__': 
    np.random.seed(1) 
 
    # First ART network for general patterns 
    network = ART(5, 10, rho=0.5)  # Input size n=5
    data = [" O ", " O O ", " O ", " O O ", " O ", " O O ", " O ", " OO O",
            " OO ", " OO O", " OO ", "OOO ", "OO ", "O ", "OO ", "OOO ", "OOOO ",
            "OOOOO"]
 
    # Process each string in 'data' and feed it to the network 
    # Each input X needs to be of length 5 (n=5 for this network) 
    for i_idx, s in enumerate(data): 
        # Convert string to binary array, pad/truncate to length 5 
        input_vec = np.zeros(5)  # Expected input size for network 
        for j_idx in range(min(len(s), 5)):  # Truncate if string is longer than 5 
            input_vec[j_idx] = (s[j_idx] == 'O') 
        Z, k = network.learn(input_vec) 
        print(f"|{s}| -> class {k}") 
 
    # Second ART network for character recognition 
    A = letter_to_array([' #### ', '# #', '# #', '######', '# #', '# #', '# #']) 
    B = letter_to_array(['##### ', '# #', '# #', '##### ', '# #', '# #', '##### ']) 
    C = letter_to_array([' #### ', '# #', '# ', '# ', '# ', '# #', ' #### ']) 
    D = letter_to_array(['##### ', '# #', '# #', '# #', '# #', '# #', '##### ']) 
    E = letter_to_array(['######', '# ', '# ', '#### ', '# ', '# ', '# ']) 
    F = letter_to_array(['######', '# ', '# ', '#### ', '# ', '# ', '# ']) 
    samples = [A, B, C, D, E, F] 
 
    # The second network expects input size 6*7 = 42, which matches the flattened letters. 
    network = ART(6 * 7, 10, rho=0.15) 
    for i in range(len(samples)): 
        Z, k = network.learn(samples[i].ravel()) 
        print("%c" % (ord('A') + i), "-> class", k) 
        if Z is not None:  # Check if a class was learned before trying to print 
            print_letter(Z.reshape(7,6))
        else:
            print("No class learned for this sample")