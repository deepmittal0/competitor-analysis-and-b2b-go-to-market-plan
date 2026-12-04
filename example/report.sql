-- Rank segments by accessible gross profit.
SELECT segment,accounts*profit_per_account AS potential_profit
FROM observations
ORDER BY potential_profit DESC;
