from aiogram.fsm.state import State, StatesGroup


class RegistrationStates(StatesGroup):
    display_name = State()
    age = State()
    sex = State()
    preferred_sex = State()
    gap = State()
    format = State()
    wants_to_learn = State()
    learn_priority = State()
    learn_more = State()
    can_teach = State()
    teach_level = State()
    teach_more = State()
    confirm_skill = State()