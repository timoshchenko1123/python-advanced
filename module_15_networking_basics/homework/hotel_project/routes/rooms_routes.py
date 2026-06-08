from flask import Blueprint, render_template, request, redirect, url_for, jsonify

from module_15_networking_basics.homework.hotel_project.services.rooms_service import RoomError
from services.rooms_service import RoomError

def create_rooms_bp(rooms_service):

    rooms_bp = Blueprint('rooms', __name__)

    @rooms_bp.route('/room', methods=['GET'])
    def get_available_rooms():
        check_in = request.args.get('checkIn', type=int)
        check_out = request.args.get('checkOut', type=int)
        guest_num = request.args.get('guestsNum', type=int)

        if not check_in or not check_out or not guest_num:
            result = rooms_service.get_all_rooms()
        else:
            result = rooms_service.get_available_rooms(guest_num, check_in, check_out)
        return jsonify({'rooms': result}), 200

    @rooms_bp.route('/all-rooms', methods=['GET'])
    def get_all_rooms():
        result = rooms_service.get_all_rooms()
        return jsonify({'rooms': result}), 200

    @rooms_bp.route('/add-room', methods=['POST'])
    def add_room():
        data = request.get_json()

        rooms = rooms_service.add_room(
            room_floor=data['floor'],
            room_beds=data['beds'],
            guest_num=data['guestNum'],
            price=data['price']
        )
        return jsonify({'rooms': rooms}), 200

    @rooms_bp.route('/booking', methods=['POST'])
    def booking():
        data = request.get_json()

        try:
            rooms_service.book_room(
                room_id=data['roomId'],
                first_name=data['firstName'],
                last_name=data['lastName'],
                check_in=data['bookingDates']['checkIn'],
                check_out=data['bookingDates']['checkOut']
            )
            return jsonify({'message': f'комната {data["roomId"]} успешно забронирована'}), 200
        except RoomError:
            return jsonify({'error': f'комната {data["roomId"]} уже забронирована на эти даты'}), 409

    return rooms_bp


