"""Group Project Part 2 tests"""
# Brandon Smith, Benjamin Joseph, Michael Hoppes
# CS362
# Fall 2025
# Implement 3 defined functions and associated test files


import unittest
from task import my_datetime, is_leap_year, conv_num, conv_endian

class TestCase(unittest.TestCase):
    """
    Unit tests for conv_num, my_datetime, and conv_endian functions
    """

    # --------------------------
    # Function 1
    # ---------------------------

    # Test general invalid inputs
    # test empty string returns None
    def test_f1_empty(self):
        self.assertIsNone(conv_num(''))

    # test whitespace returns None
    def test_f1_spaces(self):
        self.assertIsNone(conv_num('     '))

    # test invalid characters returns None
    def test_f1_invalid(self):
        self.assertIsNone(conv_num('tuwp'))

    # test object other than string returns None
    def test_f1_wrong_obj(self):
        self.assertIsNone(conv_num([0, 4, 6, 8, 9]))

    # test None object returns None
    def test_f1_None(self):
        self.assertIsNone(conv_num(None))

    # tests two negative signs returns None
    def test_f1_two_negs(self):
        self.assertIsNone(conv_num('--345'))

    # Test invalid integers
    # test integer with space returns None
    def test_f1_int_space(self):
        self.assertIsNone(conv_num(' 45599'))

    # test multiple spaces in integer returns None
    def test_f1_int_spaces(self):
        self.assertIsNone(conv_num('452 999'))

    # test integer object returns None
    def test_f1_int_num(self):
        self.assertIsNone(conv_num(34567))

    # test invalid character in integer returns None
    def test_f1_int_char(self):
        self.assertIsNone(conv_num('345%892'))

    # Test invalid float
    # test float with space returns None
    def test_f1_float_space(self):
        self.assertIsNone(conv_num('0.45 678'))

    # test float with more than 1 period returns None
    def test_f1_float_periods(self):
        self.assertIsNone(conv_num('4562.567.56'))

    # test float with invalid character returns None
    def test_f1_float_char(self):
        self.assertIsNone(conv_num('452.&456'))

    # test float object returns None
    def test_f1_float_num(self):
        self.assertIsNone(conv_num(345.12))

    # Test invalid hex
    # test hex number with space returns None
    def test_f1_hex_space(self):
        self.assertIsNone(conv_num('0xFD A'))

    # test hex number with period returns None
    def test_f1_hex_periods(self):
        self.assertIsNone(conv_num('0xFD9.AB'))

    # test hex number with invalid character returns None
    def test_f1_hex_char(self):
        self.assertIsNone(conv_num('0xAB&E'))

    # test hex number with only prefix returns None
    def test_f1_hex_no_suffix(self):
        self.assertIsNone(conv_num('0x'))

    # Test valid integer
    # test valid int string returns same integer
    def test_f1_int_valid(self):
        self.assertEqual(conv_num('12345'), 12345)

    # test integer with leading zeroes returns int
    def test_f1_int_valid_zeroes(self):
        self.assertEqual(conv_num('000004'), 4)

    # test integer string of 1 character returns single int
    def test_f1_int_short(self):
        self.assertEqual(conv_num('1'), 1)

    # test integer string of 0 returns int 0
    def test_f1_int_zero(self):
        self.assertEqual(conv_num('0'), 0)

    # test negative single int string returns negative int
    def test_f1_int_neg(self):
        self.assertEqual(conv_num('-6'), -6)

    # test int string returns type int
    def test_f1_int_type(self):
        self.assertIsInstance(conv_num('00563'), int)

    # test negative int string returns type int
    def test_f1_int_neg_type(self):
        self.assertIsInstance(conv_num('-00563'), int)

    # Test valid floats
    # test float string returns expected float
    def test_f1_float_valid(self):
        self.assertEqual(conv_num('123.45'), 123.45)

    # test float string with leading zeroes returns expected float
    def test_f1_float_valid_leading_zeroes(self):
        self.assertEqual(conv_num('000.45'), 0.45)

    # test float string of one character returns expected float
    def test_f1_float_short(self):
        self.assertEqual(conv_num('.1'), 0.1)

    # test float string of 0 returns float 0.0
    def test_f1_float_zero(self):
        self.assertEqual(conv_num('0.0'), 0.0)

    # test neg float string returns expected negative float
    def test_f1_float_neg(self):
        self.assertEqual(conv_num('-345.004'), -345.004)

    # test float string with trailing zeroes returns expected float
    def test_f1_float_trail_zeroes(self):
        self.assertEqual(conv_num('56.340000'), 56.34)

    # test float string returns type float
    def test_f1_float_type(self):
        self.assertIsInstance(conv_num('0.253'), float)

    # test negative float string returns type float
    def test_f1_float_neg_type(self):
        self.assertIsInstance(conv_num('-654.2'), float)

    # Test valid hexadecimal numbers
    # test valid hexadecimal string returns expected integer
    def test_f1_hex_valid(self):
        self.assertEqual(conv_num('0x62BE43'), 6471235)

    # test short hexadecimal string of single letter returns expected integer
    def test_f1_hex_valid_short_letter(self):
        self.assertEqual(conv_num('0xF'), 15)

    # test short hexadecimal string of single digit returns expected integer
    def test_f1_hex_short_num(self):
        self.assertEqual(conv_num('0x3'), 3)

    # test hex string prefix with uppercsae X returns expected integer
    def test_f1_hex_upper_X(self):
        self.assertEqual(conv_num('0X270B'), 9995)

    # test hex string with lowercase letters returns expected integer
    def test_f1_hex_lower(self):
        self.assertEqual(conv_num('0x62be43'), 6471235)

    # test negative hex string returns expected integer
    def test_f1_hex_neg(self):
        self.assertEqual(conv_num('-0x270B'), -9995)

    # test postive hex string returns type int
    def test_f1_hex_type(self):
        self.assertIsInstance(conv_num('0x278D'), int)

    # test negative hex string returns type int
    def test_f1_hex_neg_type(self):
        self.assertIsInstance(conv_num('-0x278D'), int)


    # -----------------------
    # Function 2
    # -----------------------
    # Constants used in testing
    ONE_DAY = 86400
    ONE_YEAR = 31536000

    # Test my_datetime function
    # Case provided with specs, start of epoch
    def test_f2_zero(self):
        self.assertEqual('01-01-1970', my_datetime(0))

    # Case provided with specs
    def test_f2_regular(self):
        self.assertEqual('11-29-1973', my_datetime(123456789))

    # Case provided with specs
    def test_f2_future(self):
        self.assertEqual('12-22-2282', my_datetime(9876543210))

    # Case provided with specs
    def test_f2_far_future(self):
        self.assertEqual('02-29-8360', my_datetime(201653971200))

    # Timestamp of one day
    def test_f2_one_day(self):
        self.assertEqual('01-02-1970', my_datetime(self.ONE_DAY))

    # Timestamp of one month
    def test_f2_one_month(self):
        self.assertEqual('02-01-1970', my_datetime(self.ONE_DAY * 31))

    # Timestamp of two month, January (31) and February (28, non leap year)
    def test_f2_two_months_jan_feb(self):
        self.assertEqual('03-01-1970', my_datetime(self.ONE_DAY * 59))

    # Timestamp of one year
    def test_f2_one_year(self):
        self.assertEqual('01-01-1971', my_datetime(self.ONE_YEAR))

    # Timestamp of one month + one day
    def test_f2_one_month_and_one_day(self):
        self.assertEqual('02-02-1970', my_datetime(self.ONE_DAY * 32))

    # Timestamp of one year + one month + one day
    def test_f2_one_year_one_month_and_one_day(self):
        self.assertEqual('02-02-1971', my_datetime(self.ONE_YEAR + self.ONE_DAY * 32))

    # Timestamp of 1 second (no date change)
    def test_f2_non_perfect_day(self):
        self.assertEqual('01-01-1970', my_datetime(1))

    # Timestamp of one day - 1 second (no date change)
    def test_f2_non_perfect_almost_full_day(self):
        self.assertEqual('01-01-1970', my_datetime(self.ONE_DAY - 1))


    # Test is_leap_year function
    # 1970 is not a leap year
    def test_leap_year_1970(self):
        self.assertFalse(is_leap_year(1970))

    # 1972 is a leap year
    def test_leap_year_1972(self):
        self.assertTrue(is_leap_year(1972))

    # 2000 is a leap year
    def test_leap_year_2000(self):
        self.assertTrue(is_leap_year(2000))

    # 2200 is not a leap year
    def test_leap_year_2200(self):
        self.assertFalse(is_leap_year(2200))

    # -------------------
    # Function 3
    # -------------------

    # test big endian conversion of a positive integer
    def test_f3_big_endian_pos(self):
        self.assertEqual(conv_endian(954786, 'big'), '0E 91 A2')

    # test big endian conversion of a negative integer
    def test_f3_big_endian_neg(self):
        self.assertEqual(conv_endian(-954786, 'big'), '-0E 91 A2')

    # test little endian conversion of a positive integer
    def test_f3_little_endian_pos(self):
        self.assertEqual(conv_endian(954786, 'little'), 'A2 91 0E')

    # test little endian conversion of a negative integer
    def test_f3_little_endian_neg(self):
        self.assertEqual(conv_endian(-954786, 'little'), '-A2 91 0E')

    # test conversion of zero
    def test_f3_zero(self):
        self.assertEqual(conv_endian(0), '00')

    # test conversion of invalid little endian string
    def test_f3_invalid_little_endian(self):
        self.assertIsNone(conv_endian(954786, 'littl'))

    # test conversion of a non integer
    def test_f3_non_integer(self):
        self.assertIsNone(conv_endian('1.1', 'big'))

    # test conversion of multiples of 16
    def test_f3_multiples_of_16(self):
        self.assertEqual(conv_endian(16), '10')

    # test conversion of small double digit integer
    def test_f3_small_double_digit(self):
        self.assertEqual(conv_endian(11), '0B')


if __name__ == '__main__':
    unittest.main()
