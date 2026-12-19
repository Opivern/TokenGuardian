# -*- coding: utf-8 -*-
"""TokenGuardian 核心 OTP 算法的基础测试。"""

import unittest

from token_guardian.core.otp import HOTP, TOTP


class OTPTests(unittest.TestCase):
    # RFC 4226 附录 D 的测试密钥（ASCII: 12345678901234567890）
    SECRET = "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"

    def test_hotp_rfc4226_vectors(self):
        self.assertEqual(HOTP.generate_hotp(self.SECRET, 0), "755224")
        self.assertEqual(HOTP.generate_hotp(self.SECRET, "1"), "287082")
        self.assertEqual(HOTP.generate_hotp(self.SECRET, 2), "359152")

    def test_totp_returns_six_digits(self):
        code = TOTP.get_totp_token("JBSWY3DPEHPK3PXP")
        self.assertEqual(len(code), 6)
        self.assertTrue(code.isdigit())

    def test_validate_secret(self):
        self.assertTrue(TOTP.validate_secret("JBSWY3DPEHPK3PXP"))
        with self.assertRaises(ValueError):
            TOTP.validate_secret("not valid base32 !!!")

    def test_invalid_counter(self):
        with self.assertRaises(ValueError):
            HOTP.generate_hotp(self.SECRET, "abc")


if __name__ == "__main__":
    unittest.main()
