package entity

import (
	"testing"
	"time"
)

// ─────────────────────────────────────────────────────────────
// TC-ROOM-ENTITY-01  Room.IsValid()
// ─────────────────────────────────────────────────────────────

func TestRoom_IsValid(t *testing.T) {
	tests := []struct {
		name     string
		room     Room
		expected bool
	}{
		// [TC-ROOM-ENTITY-01a] RoomNumber > 0 and Capacity > 0 → true
		{
			name:     "TC-ROOM-ENTITY-01a: Valid room",
			room:     Room{RoomNumber: 1, Capacity: 100},
			expected: true,
		},
		// [TC-ROOM-ENTITY-01b] RoomNumber = 0 → false
		{
			name:     "TC-ROOM-ENTITY-01b: Zero room number",
			room:     Room{RoomNumber: 0, Capacity: 100},
			expected: false,
		},
		// [TC-ROOM-ENTITY-01c] Negative RoomNumber → false
		{
			name:     "TC-ROOM-ENTITY-01c: Negative room number",
			room:     Room{RoomNumber: -1, Capacity: 100},
			expected: false,
		},
		// [TC-ROOM-ENTITY-01d] Capacity = 0 → false
		{
			name:     "TC-ROOM-ENTITY-01d: Zero capacity",
			room:     Room{RoomNumber: 5, Capacity: 0},
			expected: false,
		},
		// [TC-ROOM-ENTITY-01e] Negative Capacity → false
		{
			name:     "TC-ROOM-ENTITY-01e: Negative capacity",
			room:     Room{RoomNumber: 5, Capacity: -50},
			expected: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := tt.room.IsValid()
			if result != tt.expected {
				t.Errorf("IsValid() = %v, want %v", result, tt.expected)
			}
		})
	}
}

// ─────────────────────────────────────────────────────────────
// TC-ROOM-ENTITY-02  CreateRoomRequest.ToRoom()
// ─────────────────────────────────────────────────────────────

func TestCreateRoomRequest_ToRoom(t *testing.T) {
	// [TC-ROOM-ENTITY-02a] Default status = ACTIVE
	t.Run("TC-ROOM-ENTITY-02a: Default status is ACTIVE", func(t *testing.T) {
		req := &CreateRoomRequest{
			RoomNumber: 3,
			Capacity:   80,
			RoomType:   RoomTypeStandard,
		}
		room := req.ToRoom()
		if room.Status != RoomStatusActive {
			t.Errorf("Expected status ACTIVE, got %v", room.Status)
		}
		if room.RoomNumber != 3 {
			t.Errorf("Expected RoomNumber 3, got %v", room.RoomNumber)
		}
		if room.Capacity != 80 {
			t.Errorf("Expected Capacity 80, got %v", room.Capacity)
		}
		if room.RoomType != RoomTypeStandard {
			t.Errorf("Expected RoomType STANDARD, got %v", room.RoomType)
		}
	})
}

// ─────────────────────────────────────────────────────────────
// TC-ROOM-ENTITY-03  ToRoomResponse()
// ─────────────────────────────────────────────────────────────

func TestToRoomResponse(t *testing.T) {
	now := time.Now()

	// [TC-ROOM-ENTITY-03a] Correctly converts entity to response DTO
	t.Run("TC-ROOM-ENTITY-03a: Convert entity to response", func(t *testing.T) {
		room := &Room{
			Id:         "r-1",
			RoomNumber: 2,
			Capacity:   120,
			RoomType:   RoomTypeVIP,
			Status:     RoomStatusActive,
			CreatedAt:  now,
		}
		resp := ToRoomResponse(room)
		if resp == nil {
			t.Fatal("Expected non-nil response")
		}
		if resp.Id != "r-1" {
			t.Errorf("Expected Id r-1, got %v", resp.Id)
		}
		if resp.RoomNumber != 2 {
			t.Errorf("Expected RoomNumber 2, got %v", resp.RoomNumber)
		}
		if resp.Status != RoomStatusActive {
			t.Errorf("Expected status ACTIVE, got %v", resp.Status)
		}
	})

	// [TC-ROOM-ENTITY-03b] nil input → nil output
	t.Run("TC-ROOM-ENTITY-03b: Nil room returns nil", func(t *testing.T) {
		resp := ToRoomResponse(nil)
		if resp != nil {
			t.Errorf("Expected nil response for nil room, got %v", resp)
		}
	})
}

// ─────────────────────────────────────────────────────────────
// TC-ROOM-ENTITY-04  ToRoomsResponse() — list mapping
// ─────────────────────────────────────────────────────────────

func TestToRoomsResponse(t *testing.T) {
	now := time.Now()

	// [TC-ROOM-ENTITY-04a] List is correctly mapped with paging metadata
	t.Run("TC-ROOM-ENTITY-04a: List mapped correctly", func(t *testing.T) {
		rooms := []*Room{
			{Id: "r1", RoomNumber: 1, Capacity: 100, RoomType: RoomTypeStandard, Status: RoomStatusActive, CreatedAt: now},
			{Id: "r2", RoomNumber: 2, Capacity: 50, RoomType: RoomTypeVIP, Status: RoomStatusActive, CreatedAt: now},
		}
		resp := ToRoomsResponse(rooms, 1, 10, 2)
		if len(resp.Data) != 2 {
			t.Errorf("Expected 2 rooms in response, got %v", len(resp.Data))
		}
		if resp.Paging == nil {
			t.Error("Expected paging metadata, got nil")
		}
	})
}
