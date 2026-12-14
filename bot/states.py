from aiogram.fsm.state import State, StatesGroup


class RegistrationStates(StatesGroup):
    display_name = State()
    age = State()
    sex = State()
    preferred_sex = State()
    gap = State()
    format = State()
    wants_to_learn = State()
    can_teach = State()