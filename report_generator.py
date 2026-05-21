from datetime import datetime

def generate_report(target, findings):

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report = "\n==============================\n"
    report += "      SENTINELSCAN REPORT\n"
    report += "==============================\n"
    report += f"Target: {target}\n"
    report += f"Scan Time: {current_time}\n"
    report += "------------------------------\n"
    report += "Findings:\n"

    if not findings:
        report += "- No vulnerabilities detected.\n"
    else:
        for item in findings:
            report += f"- {item}\n"

    report += "------------------------------\n"

    risk = "LOW"
    for item in findings:
        if "SQL" in item or "WEAK" in item:
            risk = "HIGH"
        elif "OPEN" in item:
            risk = "MEDIUM"

    report += f"Overall Risk Level: {risk}\n"
    report += "------------------------------\n"

    report += "Recommendations:\n"
    if risk == "HIGH":
        report += "- Immediate security patching required.\n"
        report += "- Review database and authentication layers.\n"
    elif risk == "MEDIUM":
        report += "- Close unnecessary open ports.\n"
        report += "- Improve monitoring and filtering.\n"
    else:
        report += "- System appears stable.\n"
        report += "- Continue periodic scans.\n"

    report += "==============================\n"

    return report