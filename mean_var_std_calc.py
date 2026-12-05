import numpy as np
def calculate(list):
    if len(list) != 9:
        raise ValueError('List must contain nine numbers.')
    arr1 = np.array(list)
    arr2 = arr1.reshape(3,3)
    mean_column = [arr2[:,0].mean(), arr2[:,1].mean(), arr2[:,2].mean()]
    mean_row = [arr2[0,:].mean(), arr2[1,:].mean(),arr2[2,:].mean()]
    mean_flat = arr1.mean()
    var_column = [arr2[:,0].var(), arr2[:,1].var(), arr2[:,2].var()]
    var_row =  [arr2[0,:].var(), arr2[1,:].var(), arr2[2,:].var()]
    var_flat = arr1.var()
    std_column = [arr2[:,0].std(), arr2[:,1].std(), arr2[:,2].std()]
    std_row = [arr2[0,:].std(), arr2[1,:].std(), arr2[2,:].std()]
    std_flat = arr1.std()
    min_column = [arr2[:,0].min(), arr2[:,1].min(), arr2[:,2].min()]
    min_row = [arr2[0,:].min(), arr2[1,:].min(), arr2[2,:].min()]
    min_flat = arr1.min()
    max_column = [arr2[:,0].max(), arr2[:,1].max(), arr2[:,2].max()]
    max_row = [arr2[0,:].max(), arr2[1,:].max(), arr2[2,:].max()]
    max_flat = arr1.max()
    sum_column = [arr2[:,0].sum(), arr2[:,1].sum(), arr2[:,2].sum()]
    sum_row= [arr2[0,:].sum(), arr2[1,:].sum(), arr2[2,:].sum()]
    sum_flat = arr1.sum()
    return {
    'mean': [mean_column, mean_row, mean_flat],
    'variance': [var_column, var_row, var_flat],
    'standard deviation': [std_column, std_row, std_flat],
    'max': [max_column, max_row, max_flat],
    'min': [min_column, min_row, min_flat],
    'sum': [sum_column, sum_row, sum_flat]
    }

import unittest
import mean_var_std_calc


# the test case
class UnitTests(unittest.TestCase):
    def test_calculate(self):
        actual = mean_var_std_calc.calculate([2,6,2,8,4,0,1,5,7])
        expected = {'mean': [[3.6666666666666665, 5.0, 3.0], [3.3333333333333335, 4.0, 4.333333333333333], 3.888888888888889], 'variance': [[9.555555555555557, 0.6666666666666666, 8.666666666666666], [3.555555555555556, 10.666666666666666, 6.222222222222221], 6.987654320987654], 'standard deviation': [[3.091206165165235, 0.816496580927726, 2.943920288775949], [1.8856180831641267, 3.265986323710904, 2.494438257849294], 2.6434171674156266], 'max': [[8, 6, 7], [6, 8, 7], 8], 'min': [[1, 4, 0], [2, 0, 1], 0], 'sum': [[11, 15, 9], [10, 12, 13], 35]}
        self.assertAlmostEqual(actual, expected, "Expected different output when calling 'calculate()' with '[2,6,2,8,4,0,1,5,7]'")

    def test_calculate2(self):
        actual = mean_var_std_calc.calculate([9,1,5,3,3,3,2,9,0])
        expected = {'mean': [[4.666666666666667, 4.333333333333333, 2.6666666666666665], [5.0, 3.0, 3.6666666666666665], 3.888888888888889], 'variance': [[9.555555555555555, 11.555555555555557, 4.222222222222222], [10.666666666666666, 0.0, 14.888888888888891], 9.209876543209875], 'standard deviation': [[3.0912061651652345, 3.39934634239519, 2.0548046676563256], [3.265986323710904, 0.0, 3.8586123009300755], 3.0347778408328137], 'max': [[9, 9, 5], [9, 3, 9], 9], 'min': [[2, 1, 0], [1, 3, 0], 0], 'sum': [[14, 13, 8], [15, 9, 11], 35]}
        self.assertAlmostEqual(actual, expected, "Expected different output when calling 'calculate()' with '[9,1,5,3,3,3,2,9,0]'")
    
    def test_calculate_with_few_digits(self):
        self.assertRaisesRegex(ValueError, "List must contain nine numbers.", mean_var_std_calc.calculate, [2,6,2,8,4,0,1,])

if __name__ == "__main__":
    unittest.main()