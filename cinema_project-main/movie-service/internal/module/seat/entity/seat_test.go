package entity

import (
	"testing"
	"time"
)

// ─────────────────────────────────────────────────────────────
// TC-SEAT-ENTITY-01  Seat.IsValid()
// ─────────────────────────────────────────────────────────────

func TestSeat_IsValid(t *testing.T) {
	tests := []struct {
		name     string
		seat     Seat
		expected bool
	}{
		// [TC-SEAT-ENTITY-01a] All fields present → true
		{
			name:     "TC-SEAT-ENTITY-01a: Valid seat",
			seat:     Seat{RoomId: "room-1", SeatNumber: "A1", RowNumber: "A"},
			expected: true,
		},
		// [TC-SEAT-ENTITY-01b] Empty RoomId → false
		{
			name:     "TC-SEAT-ENTITY-01b: Empty RoomId",
			seat:     Seat{RoomId: "", SeatNumber: "A1", RowNumber: "A"},
			expected: false,
		},
		// [TC-SEAT-ENTITY-01c] Empty SeatNumber → false
		{
			name:     "TC-SEAT-ENTITY-01c: Empty SeatNumber",
			seat:     Seat{RoomId: "room-1", SeatNumber: "", RowNumber: "A"},
			expected: false,
		},
		// [TC-SEAT-ENTITY-01d] Empty RowNumber → false
		{
			name:     "TC-SEAT-ENTITY-01d: Empty RowNumber",
			seat:     Seat{RoomId: "room-1", SeatNumber: "A1", RowNumber: ""},
			expected: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := tt.seat.IsValid()
			if result != tt.expected {
				t.Errorf("IsValid() = %v, want %v", result, tt.expected)
			}
		})
	}
}

// ─────────────────────────────────────────────────────────────
// TC-SEAT-ENTITY-02  GetSeatTypePriceMultiplier()
// ─────────────────────────────────────────────────────────────

func TestGetSeatTypePriceMultiplier(t *testing.T) {
	tests := []struct {
		name     string
		seatType SeatType
		expected float64
	}{
		// [TC-SEAT-ENTITY-02a] REGULAR → 1.0
		{name: "TC-SEAT-ENTITY-02a: REGULAR multiplier", seatType: SeatTypeRegular, expected: 1.0},
		// [TC-SEAT-ENTITY-02b] VIP → 1.5
		{name: "TC-SEAT-ENTITY-02b: VIP multiplier", seatType: SeatTypeVIP, expected: 1.5},
		// [TC-SEAT-ENTITY-02c] COUPLE → 2.5
		{name: "TC-SEAT-ENTITY-02c: COUPLE multiplier", seatType: SeatTypeCouple, expected: 2.5},
		// [TC-SEAT-ENTITY-02d] Unknown type → defaults to 1.0
		{name: "TC-SEAT-ENTITY-02d: Unknown type defaults to 1.0", seatType: SeatType("UNKNOWN"), expected: 1.0},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := GetSeatTypePriceMultiplier(tt.seatType)
			if result != tt.expected {
				t.Errorf("GetSeatTypePriceMultiplier(%v) = %v, want %v", tt.seatType, result, tt.expected)
			}
		})
	}
}

// ─────────────────────────────────────────────────────────────
// TC-SEAT-ENTITY-03  Seat.CalculatePrice()
// ─────────────────────────────────────────────────────────────

func TestSeat_CalculatePrice(t *testing.T) {
	tests := []struct {
		name      string
		seatType  SeatType
		basePrice float64
		expected  float64
	}{
		// [TC-SEAT-ENTITY-03a] REGULAR: 100,000 × 1.0 = 100,000
		{name: "TC-SEAT-ENTITY-03a: REGULAR price", seatType: SeatTypeRegular, basePrice: 100000, expected: 100000},
		// [TC-SEAT-ENTITY-03b] VIP: 100,000 × 1.5 = 150,000
		{name: "TC-SEAT-ENTITY-03b: VIP price", seatType: SeatTypeVIP, basePrice: 100000, expected: 150000},
		// [TC-SEAT-ENTITY-03c] COUPLE: 100,000 × 2.5 = 250,000
		{name: "TC-SEAT-ENTITY-03c: COUPLE price", seatType: SeatTypeCouple, basePrice: 100000, expected: 250000},
		// [TC-SEAT-ENTITY-03d] Base price = 0 → result = 0
		{name: "TC-SEAT-ENTITY-03d: Zero base price", seatType: SeatTypeVIP, basePrice: 0, expected: 0},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			seat := &Seat{SeatType: tt.seatType}
			result := seat.CalculatePrice(tt.basePrice)
			if result != tt.expected {
				t.Errorf("CalculatePrice(%v) = %v, want %v", tt.basePrice, result, tt.expected)
			}
		})
	}
}

// ─────────────────────────────────────────────────────────────
// TC-SEAT-ENTITY-04  CreateSeatRequest.ToSeat()
// ─────────────────────────────────────────────────────────────

func TestCreateSeatRequest_ToSeat(t *testing.T) {
	// [TC-SEAT-ENTITY-04a] Default status = AVAILABLE
	t.Run("TC-SEAT-ENTITY-04a: Default status AVAILABLE", func(t *testing.T) {
		req := &CreateSeatRequest{
			RoomId:     "room-1",
			SeatNumber: "B3",
			RowNumber:  "B",
			SeatType:   SeatTypeVIP,
		}
		seat := req.ToSeat()
		if seat.Status != SeatStatusAvailable {
			t.Errorf("Expected status AVAILABLE, got %v", seat.Status)
		}
		if seat.RoomId != "room-1" {
			t.Errorf("Expected RoomId room-1, got %v", seat.RoomId)
		}
		if seat.SeatType != SeatTypeVIP {
			t.Errorf("Expected SeatType VIP, got %v", seat.SeatType)
		}
	})
}

// ─────────────────────────────────────────────────────────────
// TC-SEAT-ENTITY-05  ToSeatResponse()
// ─────────────────────────────────────────────────────────────

func TestToSeatResponse(t *testing.T) {
	now := time.Now()

	// [TC-SEAT-ENTITY-05a] Correctly converts entity to response DTO
	t.Run("TC-SEAT-ENTITY-05a: Convert to response", func(t *testing.T) {
		seat := &Seat{
			Id:         "s-1",
			RoomId:     "r-1",
			SeatNumber: "C5",
			RowNumber:  "C",
			SeatType:   SeatTypeCouple,
			Status:     SeatStatusAvailable,
			CreatedAt:  now,
		}
		resp := ToSeatResponse(seat)
		if resp == nil {
			t.Fatal("Expected non-nil response")
		}
		if resp.Id != "s-1" {
			t.Errorf("Expected Id s-1, got %v", resp.Id)
		}
		if resp.SeatType != SeatTypeCouple {
			t.Errorf("Expected SeatType COUPLE, got %v", resp.SeatType)
		}
	})

	// [TC-SEAT-ENTITY-05b] nil input → nil output
	t.Run("TC-SEAT-ENTITY-05b: Nil returns nil", func(t *testing.T) {
		if ToSeatResponse(nil) != nil {
			t.Error("Expected nil for nil seat")
		}
	})
}

// ─────────────────────────────────────────────────────────────
// TC-SEAT-ENTITY-06  ToSeatsResponse()
// ─────────────────────────────────────────────────────────────

func TestToSeatsResponse(t *testing.T) {
	now := time.Now()

	// [TC-SEAT-ENTITY-06a] List is correctly mapped with paging metadata
	t.Run("TC-SEAT-ENTITY-06a: List mapped correctly", func(t *testing.T) {
		seats := []*Seat{
			{Id: "s1", RoomId: "r1", SeatNumber: "A1", RowNumber: "A", SeatType: SeatTypeRegular, Status: SeatStatusAvailable, CreatedAt: now},
			{Id: "s2", RoomId: "r1", SeatNumber: "A2", RowNumber: "A", SeatType: SeatTypeVIP, Status: SeatStatusAvailable, CreatedAt: now},
		}
		resp := ToSeatsResponse(seats, 1, 10, 2)
		if len(resp.Data) != 2 {
			t.Errorf("Expected 2 seats, got %v", len(resp.Data))
		}
		if resp.Paging == nil {
			t.Error("Expected paging metadata, got nil")
		}
	})
}
