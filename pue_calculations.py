#!/usr/bin/env python3
"""
Data Center Lab 4: PuE (Power Usage Effectiveness) calculations.
Uses NordPool aggregate electricity price for Lithuania on 03-01 (2024-03-01: €52.47/MWh).
"""

HOURS_PER_YEAR = 8760

# NordPool Lithuania aggregate price 2024-03-01 (source: energyineu.com)
PRICE_03_01_EUR_MWH = 52.47


def total_power_mw(it_power_mw: float, pue: float) -> float:
    """Total facility power = IT power × PuE."""
    return it_power_mw * pue


def energy_mwh(power_mw: float, hours: float = HOURS_PER_YEAR) -> float:
    """Energy consumption in MWh."""
    return power_mw * hours


def cost_eur(energy_mwh: float, price_eur_mwh: float) -> float:
    """Energy cost in EUR."""
    return energy_mwh * price_eur_mwh


def task1_savings() -> dict:
    """
    Task 1: 6 MW IT DC, PuE 1.8 → 1.3.
    Annual savings in EUR.
    """
    it_power = 6  # MW
    pue_old, pue_new = 1.8, 1.3

    power_old = total_power_mw(it_power, pue_old)
    power_new = total_power_mw(it_power, pue_new)
    power_saved = power_old - power_new

    energy_saved = energy_mwh(power_saved)
    savings_eur = cost_eur(energy_saved, PRICE_03_01_EUR_MWH)

    return {
        "it_power_mw": it_power,
        "pue_old": pue_old,
        "pue_new": pue_new,
        "power_saved_mw": power_saved,
        "energy_saved_mwh": energy_saved,
        "savings_eur": savings_eur,
        "price_eur_mwh": PRICE_03_01_EUR_MWH,
    }


def task2_payback() -> dict:
    """
    Task 2: 4 MW IT DC, €500k investment, PuE 1.6 → 1.3.
    Payback period in years.
    """
    it_power = 4  # MW
    investment_eur = 500_000
    pue_old, pue_new = 1.6, 1.3

    power_saved = total_power_mw(it_power, pue_old) - total_power_mw(it_power, pue_new)
    energy_saved = energy_mwh(power_saved)
    annual_savings = cost_eur(energy_saved, PRICE_03_01_EUR_MWH)
    payback_years = investment_eur / annual_savings

    return {
        "it_power_mw": it_power,
        "investment_eur": investment_eur,
        "pue_old": pue_old,
        "pue_new": pue_new,
        "annual_savings_eur": annual_savings,
        "payback_years": payback_years,
        "price_eur_mwh": PRICE_03_01_EUR_MWH,
    }


def task3_seasonal_model() -> dict:
    """
    Task 3: Annual costs with half-year winter, half-year summer.
    Winter: higher price (heating demand). Summer: lower (more renewables).
    03-01 (March) is transitional; winter/summer from typical Baltic spread.
    """
    it_power = 6  # MW (use same as Task 1 for comparison)
    pue = 1.3

    # Typical Baltic spread (03-01 ≈ 52.47): winter higher, summer lower
    price_winter = 70.0   # €/MWh (Oct–Mar, heating demand)
    price_summer = 35.0   # €/MWh (Apr–Sep, more renewables)

    hours_half_year = HOURS_PER_YEAR / 2
    total_power = total_power_mw(it_power, pue)
    energy_half = energy_mwh(total_power, hours_half_year)

    cost_winter = cost_eur(energy_half, price_winter)
    cost_summer = cost_eur(energy_half, price_summer)
    cost_seasonal = cost_winter + cost_summer

    # Uniform (03-01 price all year)
    cost_uniform = cost_eur(energy_mwh(total_power), PRICE_03_01_EUR_MWH)
    difference = cost_seasonal - cost_uniform

    return {
        "it_power_mw": it_power,
        "pue": pue,
        "price_winter_eur_mwh": price_winter,
        "price_summer_eur_mwh": price_summer,
        "cost_winter_eur": cost_winter,
        "cost_summer_eur": cost_summer,
        "cost_seasonal_eur": cost_seasonal,
        "cost_uniform_eur": cost_uniform,
        "difference_eur": difference,
        "reference_price_eur_mwh": PRICE_03_01_EUR_MWH,
    }


def main():
    print("=" * 60)
    print("DC Lab 4: PuE Calculations (NordPool LT 2024-03-01: €52.47/MWh)")
    print("=" * 60)

    t1 = task1_savings()
    print("\n[Task 1] 6 MW IT, PuE 1.8 → 1.3")
    print(f"  Power saved: {t1['power_saved_mw']:.2f} MW")
    print(f"  Energy saved: {t1['energy_saved_mwh']:,.0f} MWh/year")
    print(f"  Annual savings: €{t1['savings_eur']:,.2f}")

    t2 = task2_payback()
    print("\n[Task 2] 4 MW IT, €500k investment, PuE 1.6 → 1.3")
    print(f"  Annual savings: €{t2['annual_savings_eur']:,.2f}")
    print(f"  Payback period: {t2['payback_years']:.2f} years")

    t3 = task3_seasonal_model()
    print("\n[Task 3] Seasonal model (half winter, half summer)")
    print(f"  Winter price: €{t3['price_winter_eur_mwh']:.2f}/MWh")
    print(f"  Summer price: €{t3['price_summer_eur_mwh']:.2f}/MWh")
    print(f"  Cost (seasonal): €{t3['cost_seasonal_eur']:,.2f}")
    print(f"  Cost (uniform):  €{t3['cost_uniform_eur']:,.2f}")
    print(f"  Difference: €{t3['difference_eur']:,.2f} ({t3['difference_eur']/t3['cost_uniform_eur']*100:+.1f}%)")


if __name__ == "__main__":
    main()
