from dataclasses import dataclass

@dataclass
class Room:
    room_id: int
    room_floor: int
    room_beds: int
    guest_num: int
    price: int

    def to_dict(self):
        return {
            'roomId': self.room_id,
            'floor': self.room_floor,
            'beds': self.room_beds,
            'guestNum': self.guest_num,
            'price': self.price
        }