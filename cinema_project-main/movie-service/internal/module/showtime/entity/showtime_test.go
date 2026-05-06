package entity

import (
	"testing"
	"time"
)

// ─────────────────────────────────────────────────────────────
// TC-SHOWTIME-ENTITY-01  TruncateToHalfHour()
// ─────────────────────────────────────────────────────────────

func TestTruncateToHalfHour(t *testing.T) {
	loc := time.UTC

	tests := []struct {
		name     string
		input    time.Time
		expected time.Time
	}{
		// [TC-SHOWTIME-ENTITY-01a] Minutes < 30 → rounds down to :00
		{
			name:     "TC-SHOWTIME-ENTITY-01a: Minutes < 30 truncated to :00",
			input:    time.Date(2024, 6, 1, 14, 20, 0, 0, loc),
			expected: time.Date(2024, 6, 1, 14, 0, 0, 0, loc),
		},
		// [TC-SHOWTIME-ENTITY-01b] Minutes = 29 → rounds down to :00 (boundary)
		{
			name:     "TC-SHOWTIME-ENTITY-01b: Minutes = 29 truncated to :00",
			input:    time.Date(2024, 6, 1, 14, 29, 0, 0, loc),
			expected: time.Date(2024, 6, 1, 14, 0, 0, 0, loc),
		},
		// [TC-SHOWTIME-ENTITY-01c] Minutes = 30 → stays at :30 (boundary)
		{
			name:     "TC-SHOWTIME-ENTITY-01c: Minutes = 30 stays at :30",
			input:    time.Date(2024, 6, 1, 14, 30, 0, 0, loc),
			expected: time.Date(2024, 6, 1, 14, 30, 0, 0, loc),
		},
		// [TC-SHOWTIME-ENTITY-01d] Minutes = 55 → rounds down to :30
		{
			name:     "TC-SHOWTIME-ENTITY-01d: Minutes = 55 truncated to :30",
			input:    time.Date(2024, 6, 1, 14, 55, 0, 0, loc),
			expected: time.Date(2024, 6, 1, 14, 30, 0, 0, loc),
		},
		// [TC-SHOWTIME-ENTITY-01e] Seconds and nanoseconds are zeroed out
		{
			name:     "TC-SHOWTIME-ENTITY-01e: Seconds and nanoseconds cleared",
			input:    time.Date(2024, 6, 1, 10, 15, 45, 999999, loc),
			expected: time.Date(2024, 6, 1, 10, 0, 0, 0, loc),
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := TruncateToHalfHour(tt.input)
			if !result.Equal(tt.expected) {
				t.Errorf("TruncateToHalfHour(%v) = %v, want %v", tt.input, result, tt.expected)
			}
		})
	}
}

// ─────────────────────────────────────────────────────────────
// TC-SHOWTIME-ENTITY-02  Showtime.IsValid()
// ─────────────────────────────────────────────────────────────

func TestShowtime_IsValid(t *testing.T) {
	now := time.Now()
	future := now.Add(2 * time.Hour)

	tests := []struct {
		name     string
		showtime Showtime
		expected bool
	}{
		// [TC-SHOWTIME-ENTITY-02a] All conditions met → true
		{
			name: "TC-SHOWTIME-ENTITY-02a: Valid showtime",
			showtime: Showtime{
				MovieId: "m-1", RoomId: "r-1", BasePrice: 50000,
				StartTime: now, EndTime: future,
			},
			expected: true,
		},
		// [TC-SHOWTIME-ENTITY-02b] Empty MovieId → false
		{
			name: "TC-SHOWTIME-ENTITY-02b: Empty MovieId",
			showtime: Showtime{
				MovieId: "", RoomId: "r-1", BasePrice: 50000,
				StartTime: now, EndTime: future,
			},
			expected: false,
		},
		// [TC-SHOWTIME-ENTITY-02c] Empty RoomId → false
		{
			name: "TC-SHOWTIME-ENTITY-02c: Empty RoomId",
			showtime: Showtime{
				MovieId: "m-1", RoomId: "", BasePrice: 50000,
				StartTime: now, EndTime: future,
			},
			expected: false,
		},
		// [TC-SHOWTIME-ENTITY-02d] Negative BasePrice → false
		{
			name: "TC-SHOWTIME-ENTITY-02d: Negative BasePrice",
			showtime: Showtime{
				MovieId: "m-1", RoomId: "r-1", BasePrice: -1,
				StartTime: now, EndTime: future,
			},
			expected: false,
		},
		// [TC-SHOWTIME-ENTITY-02e] EndTime equals StartTime → false (zero duration)
		{
			name: "TC-SHOWTIME-ENTITY-02e: EndTime equals StartTime",
			showtime: Showtime{
				MovieId: "m-1", RoomId: "r-1", BasePrice: 50000,
				StartTime: now, EndTime: now,
			},
			expected: false,
		},
		// [TC-SHOWTIME-ENTITY-02f] EndTime before StartTime → false
		{
			name: "TC-SHOWTIME-ENTITY-02f: EndTime before StartTime",
			showtime: Showtime{
				MovieId: "m-1", RoomId: "r-1", BasePrice: 50000,
				StartTime: future, EndTime: now,
			},
			expected: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := tt.showtime.IsValid()
			if result != tt.expected {
				t.Errorf("IsValid() = %v, want %v", result, tt.expected)
			}
		})
	}
}

// ─────────────────────────────────────────────────────────────
// TC-SHOWTIME-ENTITY-03  Showtime.IsActiveStatus()
// ─────────────────────────────────────────────────────────────

func TestShowtime_IsActiveStatus(t *testing.T) {
	tests := []struct {
		name     string
		status   ShowtimeStatus
		expected bool
	}{
		// [TC-SHOWTIME-ENTITY-03a] SCHEDULED is active
		{name: "TC-SHOWTIME-ENTITY-03a: SCHEDULED is active", status: ShowtimeStatusScheduled, expected: true},
		// [TC-SHOWTIME-ENTITY-03b] ONGOING is active
		{name: "TC-SHOWTIME-ENTITY-03b: ONGOING is active", status: ShowtimeStatusOngoing, expected: true},
		// [TC-SHOWTIME-ENTITY-03c] COMPLETED is not active
		{name: "TC-SHOWTIME-ENTITY-03c: COMPLETED is not active", status: ShowtimeStatusCompleted, expected: false},
		// [TC-SHOWTIME-ENTITY-03d] CANCELED is not active
		{name: "TC-SHOWTIME-ENTITY-03d: CANCELED is not active", status: ShowtimeStatusCanceled, expected: false},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			s := &Showtime{Status: tt.status}
			result := s.IsActiveStatus()
			if result != tt.expected {
				t.Errorf("IsActiveStatus() = %v, want %v", result, tt.expected)
			}
		})
	}
}

// ─────────────────────────────────────────────────────────────
// TC-SHOWTIME-ENTITY-04  Showtime.IsUpcoming()
// ─────────────────────────────────────────────────────────────

func TestShowtime_IsUpcoming(t *testing.T) {
	// [TC-SHOWTIME-ENTITY-04a] SCHEDULED with future StartTime → true
	t.Run("TC-SHOWTIME-ENTITY-04a: SCHEDULED future is upcoming", func(t *testing.T) {
		s := &Showtime{
			Status:    ShowtimeStatusScheduled,
			StartTime: time.Now().Add(1 * time.Hour),
		}
		if !s.IsUpcoming() {
			t.Error("Expected IsUpcoming() = true")
		}
	})

	// [TC-SHOWTIME-ENTITY-04b] SCHEDULED with past StartTime → false
	t.Run("TC-SHOWTIME-ENTITY-04b: SCHEDULED past is not upcoming", func(t *testing.T) {
		s := &Showtime{
			Status:    ShowtimeStatusScheduled,
			StartTime: time.Now().Add(-1 * time.Hour),
		}
		if s.IsUpcoming() {
			t.Error("Expected IsUpcoming() = false for past showtime")
		}
	})

	// [TC-SHOWTIME-ENTITY-04c] ONGOING status → false (already started)
	t.Run("TC-SHOWTIME-ENTITY-04c: ONGOING is not upcoming", func(t *testing.T) {
		s := &Showtime{
			Status:    ShowtimeStatusOngoing,
			StartTime: time.Now().Add(1 * time.Hour),
		}
		if s.IsUpcoming() {
			t.Error("Expected IsUpcoming() = false for ONGOING")
		}
	})
}

// ─────────────────────────────────────────────────────────────
// TC-SHOWTIME-ENTITY-05  Showtime.IsOngoing()
// ─────────────────────────────────────────────────────────────

func TestShowtime_IsOngoing(t *testing.T) {
	now := time.Now()

	// [TC-SHOWTIME-ENTITY-05a] ONGOING status → true
	t.Run("TC-SHOWTIME-ENTITY-05a: ONGOING status is ongoing", func(t *testing.T) {
		s := &Showtime{
			Status:    ShowtimeStatusOngoing,
			StartTime: now.Add(-30 * time.Minute),
			EndTime:   now.Add(30 * time.Minute),
		}
		if !s.IsOngoing() {
			t.Error("Expected IsOngoing() = true")
		}
	})

	// [TC-SHOWTIME-ENTITY-05b] SCHEDULED and now is within the screening window → true
	t.Run("TC-SHOWTIME-ENTITY-05b: SCHEDULED within window is ongoing", func(t *testing.T) {
		s := &Showtime{
			Status:    ShowtimeStatusScheduled,
			StartTime: now.Add(-10 * time.Minute),
			EndTime:   now.Add(50 * time.Minute),
		}
		if !s.IsOngoing() {
			t.Error("Expected IsOngoing() = true for scheduled within time window")
		}
	})

	// [TC-SHOWTIME-ENTITY-05c] COMPLETED status → false
	t.Run("TC-SHOWTIME-ENTITY-05c: COMPLETED is not ongoing", func(t *testing.T) {
		s := &Showtime{
			Status:    ShowtimeStatusCompleted,
			StartTime: now.Add(-2 * time.Hour),
			EndTime:   now.Add(-1 * time.Hour),
		}
		if s.IsOngoing() {
			t.Error("Expected IsOngoing() = false for COMPLETED")
		}
	})
}

// ─────────────────────────────────────────────────────────────
// TC-SHOWTIME-ENTITY-06  Showtime.CalculateDuration()
// ─────────────────────────────────────────────────────────────

func TestShowtime_CalculateDuration(t *testing.T) {
	// [TC-SHOWTIME-ENTITY-06a] Duration = EndTime − StartTime
	t.Run("TC-SHOWTIME-ENTITY-06a: Duration calculated correctly", func(t *testing.T) {
		start := time.Date(2024, 1, 1, 14, 0, 0, 0, time.UTC)
		end := time.Date(2024, 1, 1, 16, 30, 0, 0, time.UTC)
		s := &Showtime{StartTime: start, EndTime: end}
		expected := 150 * time.Minute
		result := s.CalculateDuration()
		if result != expected {
			t.Errorf("CalculateDuration() = %v, want %v", result, expected)
		}
	})
}

// ─────────────────────────────────────────────────────────────
// TC-SHOWTIME-ENTITY-07  CreateShowtimeRequest.IsValid()
// ─────────────────────────────────────────────────────────────

func TestCreateShowtimeRequest_IsValid(t *testing.T) {
	now := time.Now()
	future := now.Add(3 * time.Hour)

	tests := []struct {
		name     string
		req      CreateShowtimeRequest
		expected bool
	}{
		// [TC-SHOWTIME-ENTITY-07a] Valid request → true
		{
			name: "TC-SHOWTIME-ENTITY-07a: Valid request",
			req: CreateShowtimeRequest{
				MovieId: "m-1", RoomId: "r-1",
				StartTime: now, EndTime: future, BasePrice: 75000,
			},
			expected: true,
		},
		// [TC-SHOWTIME-ENTITY-07b] Empty MovieId → false
		{
			name: "TC-SHOWTIME-ENTITY-07b: Empty MovieId",
			req: CreateShowtimeRequest{
				MovieId: "", RoomId: "r-1",
				StartTime: now, EndTime: future, BasePrice: 75000,
			},
			expected: false,
		},
		// [TC-SHOWTIME-ENTITY-07c] Negative BasePrice → false
		{
			name: "TC-SHOWTIME-ENTITY-07c: Negative BasePrice",
			req: CreateShowtimeRequest{
				MovieId: "m-1", RoomId: "r-1",
				StartTime: now, EndTime: future, BasePrice: -100,
			},
			expected: false,
		},
		// [TC-SHOWTIME-ENTITY-07d] EndTime = StartTime → false
		{
			name: "TC-SHOWTIME-ENTITY-07d: EndTime equals StartTime",
			req: CreateShowtimeRequest{
				MovieId: "m-1", RoomId: "r-1",
				StartTime: now, EndTime: now, BasePrice: 75000,
			},
			expected: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := tt.req.IsValid()
			if result != tt.expected {
				t.Errorf("IsValid() = %v, want %v", result, tt.expected)
			}
		})
	}
}

// ─────────────────────────────────────────────────────────────
// TC-SHOWTIME-ENTITY-08  CreateShowtimeRequest.ToShowtime()
// ─────────────────────────────────────────────────────────────

func TestCreateShowtimeRequest_ToShowtime(t *testing.T) {
	// [TC-SHOWTIME-ENTITY-08a] Time is truncated and status defaults to SCHEDULED
	t.Run("TC-SHOWTIME-ENTITY-08a: Time truncated and status SCHEDULED", func(t *testing.T) {
		start := time.Date(2024, 6, 1, 14, 20, 30, 0, time.UTC) // → 14:00
		end := time.Date(2024, 6, 1, 16, 45, 0, 0, time.UTC)   // → 16:30

		req := &CreateShowtimeRequest{
			MovieId:   "m-1",
			RoomId:    "r-1",
			StartTime: start,
			EndTime:   end,
			Format:    ShowtimeFormat2D,
			BasePrice: 50000,
		}
		showtime := req.ToShowtime()

		expectedStart := time.Date(2024, 6, 1, 14, 0, 0, 0, time.UTC)
		expectedEnd := time.Date(2024, 6, 1, 16, 30, 0, 0, time.UTC)

		if !showtime.StartTime.Equal(expectedStart) {
			t.Errorf("StartTime = %v, want %v", showtime.StartTime, expectedStart)
		}
		if !showtime.EndTime.Equal(expectedEnd) {
			t.Errorf("EndTime = %v, want %v", showtime.EndTime, expectedEnd)
		}
		if showtime.Status != ShowtimeStatusScheduled {
			t.Errorf("Status = %v, want SCHEDULED", showtime.Status)
		}
	})

	// [TC-SHOWTIME-ENTITY-08b] If EndTime <= StartTime after truncation → auto-set EndTime = StartTime + 2h
	t.Run("TC-SHOWTIME-ENTITY-08b: EndTime adjusted if invalid after truncation", func(t *testing.T) {
		start := time.Date(2024, 6, 1, 14, 20, 0, 0, time.UTC) // → 14:00
		end := time.Date(2024, 6, 1, 14, 10, 0, 0, time.UTC)   // → 14:00 (equal after truncation)

		req := &CreateShowtimeRequest{
			MovieId:   "m-1",
			RoomId:    "r-1",
			StartTime: start,
			EndTime:   end,
			Format:    ShowtimeFormat2D,
			BasePrice: 50000,
		}
		showtime := req.ToShowtime()
		expectedEnd := time.Date(2024, 6, 1, 16, 0, 0, 0, time.UTC) // 14:00 + 2h

		if !showtime.EndTime.Equal(expectedEnd) {
			t.Errorf("EndTime = %v, want %v (auto-corrected)", showtime.EndTime, expectedEnd)
		}
	})
}
