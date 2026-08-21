def authorize(action,human_approved=False):
 c={"change_standard_work","remove_control","change_staffing","release_experiment"}
 return human_approved if action in c else True