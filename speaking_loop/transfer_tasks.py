TASKS={
"polite_request":("library","Ask a librarian politely for a pencil."),
"information_question":("museum","Ask a museum employee whether admission is free."),
"clarification":("clinic_reception","Ask the receptionist to repeat an appointment instruction.")
}
def transfer_task(skill):
    if skill not in TASKS: raise ValueError("Unknown skill")
    context,objective=TASKS[skill]
    return {"skill":skill,"context":context,"objective":objective,"hint":None,"example":None,"scope":"experimental_unassisted_text_task"}
