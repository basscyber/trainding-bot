import unittest

from bot import TradingBotCore


class TradingBotCalculationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Constructor creates the exchange client but these tests never call the network.
        cls.bot = TradingBotCore()

    def test_sma_uses_the_requested_trailing_window(self):
        self.assertEqual(self.bot.calculate_sma([10, 20, 30, 40], period=2), 35)

    def test_sma_returns_zero_when_history_is_too_short(self):
        self.assertEqual(self.bot.calculate_sma([10, 20], period=3), 0)

    def test_rsi_returns_neutral_value_with_insufficient_history(self):
        self.assertEqual(self.bot.calculate_rsi([10, 11], period=2), 50)

    def test_rsi_returns_one_hundred_for_strictly_rising_prices(self):
        self.assertEqual(self.bot.calculate_rsi([10, 11, 12, 13], period=2), 100)

    def test_risk_projection_calculates_stop_and_target_prices(self):
        projection = self.bot.calculate_risk(entry_price=100, capital_usdt=100)

        self.assertEqual(projection["stop_loss_price"], 98.5)
        self.assertEqual(projection["take_profit_price"], 103.0)
        self.assertEqual(projection["trailing_trigger_price"], 101.5)


if __name__ == "__main__":
    unittest.main()
