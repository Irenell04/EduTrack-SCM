# Project: EduTrack
# CI ID: CI-013
# Version: 1.1.0
# Module: Academic Results
# Requirements: FR005, FR006
# Change Request: CR-002

results = [
    {
        "result_id": 1,
        "student_id": 1,
        "assessment_id": 1,
        "marks": 85,
        "feedback": "Good performance"
    },
    {
        "result_id": 2,
        "student_id": 2,
        "assessment_id": 1,
        "marks": 75,
        "feedback": "Satisfactory performance"
    }
]


def view_results(student_id):
    student_results = []

    for result in results:
        if result["student_id"] == student_id:
            student_results.append(result.copy())

    if not student_results:
        return "No results found"

    return student_results


def export_results_pdf(requester_id, student_id, role):
    # Verify user role and record ownership
    if role != "Student" or requester_id != student_id:
        return "Access denied"

    student_results = view_results(student_id)

    if student_results == "No results found":
        return "No results found"

    lines = [
        "EduTrack Academic Results",
        f"Student ID: {student_id}",
        ""
    ]

    for result in student_results:
        lines.extend([
            f"Assessment ID: {result['assessment_id']}",
            f"Marks: {result['marks']}",
            f"Feedback: {result['feedback']}",
            ""
        ])

    return generate_pdf(lines)


def generate_pdf(lines):
    commands = ["BT", "/F1 12 Tf", "50 780 Td"]

    for line in lines:
        safe_line = (
            line.replace("\\", "\\\\")
                .replace("(", "\\(")
                .replace(")", "\\)")
        )

        commands.append(f"({safe_line}) Tj")
        commands.append("0 -20 Td")

    commands.append("ET")

    stream = "\n".join(commands).encode(
        "latin-1", errors="replace"
    )

    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R "
        b"/MediaBox [0 0 595 842] "
        b"/Resources << /Font << /F1 4 0 R >> >> "
        b"/Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 "
        b"/BaseFont /Helvetica >>",
        b"<< /Length " + str(len(stream)).encode()
        + b" >>\nstream\n" + stream + b"\nendstream"
    ]

    pdf = b"%PDF-1.4\n"
    offsets = [0]

    for index, obj in enumerate(objects, start=1):
        offsets.append(len(pdf))
        pdf += f"{index} 0 obj\n".encode()
        pdf += obj + b"\nendobj\n"

    xref_position = len(pdf)

    pdf += f"xref\n0 {len(offsets)}\n".encode()
    pdf += b"0000000000 65535 f \n"

    for offset in offsets[1:]:
        pdf += f"{offset:010d} 00000 n \n".encode()

    pdf += (
        f"trailer\n"
        f"<< /Size {len(offsets)} /Root 1 0 R >>\n"
        f"startxref\n{xref_position}\n%%EOF\n"
    ).encode()

    return pdf
