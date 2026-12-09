"""Custom errors. Services raise these; the router turns them into HTTP responses."""


class InvalidCouponError(Exception):
    def __init__(self, code: str):
        self.code = code
        super().__init__(f"Invalid coupon: {code}")
