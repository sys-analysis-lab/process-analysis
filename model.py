# Decision Process Model
# ----------------------
# This script models decision-making under limited resources.
# Analysis is treated as a step-by-step process with cost and benefit.
#
# Модель принятия решений с учётом стоимости анализа.
# Анализ рассматривается как процесс с ограничениями.


# --- Initial state / Начальное состояние ---

analysis_cost = 0        # Total cost of analysis (time, effort, resources)
analysis_benefit = 0    # Total benefit gained from analysis

analysis_step = 0       # Number of analysis steps performed


# --- Constraints / Ограничения ---

maximum_allowed_cost = 10        # When analysis becomes too expensive
sufficient_benefit_level = 5     # When understanding is "good enough"


# --- Effect of one analysis step / Эффект одного шага анализа ---

cost_per_step = 2       # Cost added by one step of analysis
benefit_per_step = 1   # Benefit gained from one step


# --- Decision process / Процесс принятия решения ---

while True:

    # Perform one step of analysis
    # Выполняем ещё один шаг анализа
    analysis_step = analysis_step + 1
    analysis_cost = analysis_cost + cost_per_step
    analysis_benefit = analysis_benefit + benefit_per_step

    # Observe the current state
    # Наблюдаем текущее состояние
    print(
        "Step:", analysis_step,
        "| Cost:", analysis_cost,
        "| Benefit:", analysis_benefit
    )

    # Stopping condition #1:
    # Analysis is too expensive
    # Условие остановки №1: анализ стал слишком дорогим
    if analysis_cost >= maximum_allowed_cost:
        print("Decision: stop analysis (cost limit reached)")
        break

    # Stopping condition #2:
    # Result is already sufficient
    # Условие остановки №2: результат уже достаточен
    if analysis_benefit >= sufficient_benefit_level:
        print("Decision: stop analysis (benefit is sufficient)")
        break


# --- Final state / Итоговое состояние ---

print("\nFinal decision state:")
print("Total steps:", analysis_step)
print("Total cost:", analysis_cost)
print("Total benefit:", analysis_benefit)
