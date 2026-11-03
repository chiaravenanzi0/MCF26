import numpy as np
import pandas as pd
import math

class PET:
    def __init__(self, raggio, n_pixel, ris_temporale):
        self.raggio=raggio 
        self.n_pixel=n_pixel
        self.ris_temporale=ris_temporale

    def __lt__(self, altro):
        return self.raggio<altro.raggio
    def __gt__(self, altro):
        return self.raggio>altro.raggio
    def __repr__(self):
        return 'PET: {:} + {:} + {:}'.format(self.raggio, self.n_pixel, self.ris_temporale)
    