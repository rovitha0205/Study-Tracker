def update_progress(data):
    tasks = data["tasks"]

    planned = sum(t["planned_hours"] for t in tasks)
    completed = sum(t["planned_hours"] for t in tasks if t["completed"])

    if planned == 0:
        rate = 0
    else:
        rate = completed / planned

    data["stats"]["planned_hours"] = planned
    data["stats"]["actual_hours"] = completed
    data["stats"]["completion_rate"] = round(rate, 2)

    # Adaptive logic
    if rate < 0.5:
        data["stats"]["status"] = "Low performance → reduce load"
    elif rate > 0.8:
        data["stats"]["status"] = "High performance → increase difficulty"
    else:
        data["stats"]["status"] = "Normal"

    return data

def generate_plan(data):
    plans = []

    for exam in data["exams"]:
        days = exam["days_left"]
        topics = exam["topics"]

        topics_per_day = max(1, topics // days)

        day_plan = []

        start = 1

        for d in range(days):
            end = start + topics_per_day - 1

            day_plan.append({
                "day": d + 1,
                "topics": f"{start} - {end}"
            })

            start = end + 1

        plans.append({
            "subject": exam["subject"],
            "plan": day_plan
        })

    return plans