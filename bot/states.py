from aiogram.fsm.state import State, StatesGroup


class RegistrationStates(StatesGroup):
    display_name = State()