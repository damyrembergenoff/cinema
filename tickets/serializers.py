from rest_framework import serializers
from .models import Ticket
from movies.models import Hall

class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        fields = "__all__"
        model = Ticket

    def validate(self, attrs):
        hall = attrs.get("hall")
        row = attrs.get("row")
        seat_number = attrs.get("seat_number")

        if not hall:
            raise serializers.ValidationError("Hall must be set.")
        
        if row > hall.rows:
            raise serializers.ValidationError(f"Row count error: hall has {hall.rows} rows")
        
        if seat_number > hall.seats_per_row:
            raise serializers.ValidationError(f"Number of seat is incorrect: each row has {hall.seats_per_row} seats")
        
        return attrs

class TicketListSerializer(serializers.Serializer):
    session_id = serializers.IntegerField()
    hall_id = serializers.IntegerField()
    from_row = serializers.IntegerField()
    to_row = serializers.IntegerField()
    seats_of_row = serializers.IntegerField()
    price = serializers.IntegerField()

    def validate(self, attrs):
        hall_id = attrs.get("hall_id")
        from_row = attrs.get("from_row")
        to_row = attrs.get("to_row")
        seats_of_row = attrs.get("seats_of_row")

        try:
            hall = Hall.objects.get(id = hall_id)
        except Hall.DoesNotExist:
            raise serializers.ValidationError("Hall not found")
        
        if to_row > hall.rows or from_row < 1:
            raise serializers.ValidationError(f"Row count error: hall has {hall.rows} rows")
        
        if seats_of_row > hall.seats_per_row:
            raise serializers.ValidationError(f"Number of seats is incorrect: each row has {hall.seats_per_row} seats")

        if from_row > to_row:
             raise serializers.ValidationError(
                "The starting row is not entered correctly (from_row > to_row)"
            )

        return attrs