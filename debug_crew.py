from agents.financial_crew.crew import FinancialCrew
import traceback

try:
    print("Initializing FinancialCrew...")
    crew = FinancialCrew()
    print("Running FinancialCrew...")
    result = crew.run("Tesla")
    print("Result:", result)
except Exception:
    traceback.print_exc()
