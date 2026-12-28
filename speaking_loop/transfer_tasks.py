TASKS={
"polite_request":("library","Ask a librarian politely for a pencil."),
"information_question":("museum","Ask a museum employee whether admission is free."),
"clarification":("clinic_reception","Ask the receptionist to repeat an appointment instruction.")
}
TASKS.update({
"request_gallery":("gallery","Ask a gallery attendant politely for a brochure."),
"request_pool":("pool","Ask a pool attendant politely for a locker key."),
"request_post":("post_office","Ask a postal clerk politely for an envelope."),
"question_zoo":("zoo","Ask whether the zoo closes at six."),
"question_ferry":("ferry_terminal","Ask when the next ferry leaves."),
"question_market":("market","Ask whether a vendor accepts cards."),
"clarify_workshop":("workshop","Ask the instructor to repeat the safety instruction."),
"clarify_bank":("bank","Ask the clerk to explain the form again."),
"clarify_theatre":("theatre","Ask an usher to repeat the seating instruction.")
})
def transfer_task(skill):
    if skill not in TASKS: raise ValueError("Unknown skill")
    context,objective=TASKS[skill]
    return {"task_id":skill,"skill":({"request":"polite_request","question":"information_question","clarify":"clarification"}.get(skill.split("_")[0],skill)),"context":context,"objective":objective,"hint":None,"example":None,"scope":"experimental_unassisted_text_task"}
