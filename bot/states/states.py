from aiogram.fsm.state import StatesGroup, State

class RegisterStates(StatesGroup):
    language = State()         # til tanlash
    in_function = State()      # function ketma-ketligi