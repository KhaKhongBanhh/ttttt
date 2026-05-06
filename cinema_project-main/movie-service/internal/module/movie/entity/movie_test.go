package entity

import "testing"

// ─────────────────────────────────────────────────────────────
// TC-MOVIE-ENTITY-01  Movie.IsValid()
// ─────────────────────────────────────────────────────────────

func TestMovie_IsValid(t *testing.T) {
	tests := []struct {
		name     string
		movie    Movie
		expected bool
	}{
		// [TC-MOVIE-ENTITY-01a] Valid title and duration > 0 → true
		{
			name:     "TC-MOVIE-ENTITY-01a: Valid movie",
			movie:    Movie{Title: "Avengers", Duration: 120},
			expected: true,
		},
		// [TC-MOVIE-ENTITY-01b] Empty title → false
		{
			name:     "TC-MOVIE-ENTITY-01b: Empty title",
			movie:    Movie{Title: "", Duration: 120},
			expected: false,
		},
		// [TC-MOVIE-ENTITY-01c] Duration = 0 → false
		{
			name:     "TC-MOVIE-ENTITY-01c: Zero duration",
			movie:    Movie{Title: "Test", Duration: 0},
			expected: false,
		},
		// [TC-MOVIE-ENTITY-01d] Negative duration → false
		{
			name:     "TC-MOVIE-ENTITY-01d: Negative duration",
			movie:    Movie{Title: "Test", Duration: -1},
			expected: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := tt.movie.IsValid()
			if result != tt.expected {
				t.Errorf("IsValid() = %v, want %v", result, tt.expected)
			}
		})
	}
}

// ─────────────────────────────────────────────────────────────
// TC-MOVIE-ENTITY-02  Movie.CanTransitionTo()
// ─────────────────────────────────────────────────────────────

func TestMovie_CanTransitionTo(t *testing.T) {
	tests := []struct {
		name      string
		current   MovieStatus
		newStatus MovieStatus
		expected  bool
	}{
		// [TC-MOVIE-ENTITY-02a] UPCOMING → SHOWING is valid
		{
			name:      "TC-MOVIE-ENTITY-02a: UPCOMING to SHOWING",
			current:   MovieStatusUpcoming,
			newStatus: MovieStatusShowing,
			expected:  true,
		},
		// [TC-MOVIE-ENTITY-02b] UPCOMING → ENDED is invalid (skipping states)
		{
			name:      "TC-MOVIE-ENTITY-02b: UPCOMING to ENDED (invalid)",
			current:   MovieStatusUpcoming,
			newStatus: MovieStatusEnded,
			expected:  false,
		},
		// [TC-MOVIE-ENTITY-02c] SHOWING → ENDED is valid
		{
			name:      "TC-MOVIE-ENTITY-02c: SHOWING to ENDED",
			current:   MovieStatusShowing,
			newStatus: MovieStatusEnded,
			expected:  true,
		},
		// [TC-MOVIE-ENTITY-02d] SHOWING → UPCOMING is invalid (going backwards)
		{
			name:      "TC-MOVIE-ENTITY-02d: SHOWING to UPCOMING (invalid)",
			current:   MovieStatusShowing,
			newStatus: MovieStatusUpcoming,
			expected:  false,
		},
		// [TC-MOVIE-ENTITY-02e] ENDED → any status is invalid (terminal state)
		{
			name:      "TC-MOVIE-ENTITY-02e: ENDED to UPCOMING (invalid)",
			current:   MovieStatusEnded,
			newStatus: MovieStatusUpcoming,
			expected:  false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			movie := Movie{Status: tt.current}
			result := movie.CanTransitionTo(tt.newStatus)
			if result != tt.expected {
				t.Errorf("CanTransitionTo(%v) = %v, want %v", tt.newStatus, result, tt.expected)
			}
		})
	}
}

// ─────────────────────────────────────────────────────────────
// TC-MOVIE-ENTITY-03  CreateMovieRequest.ToEntity()
// ─────────────────────────────────────────────────────────────

func TestCreateMovieRequest_ToEntity(t *testing.T) {
	// [TC-MOVIE-ENTITY-03a] No status provided → defaults to UPCOMING
	t.Run("TC-MOVIE-ENTITY-03a: Default status is UPCOMING", func(t *testing.T) {
		req := &CreateMovieRequest{
			Title:    "Inception",
			Duration: 148,
		}
		movie := req.ToEntity()
		if movie.Status != MovieStatusUpcoming {
			t.Errorf("Expected status UPCOMING, got %v", movie.Status)
		}
		if movie.Title != "Inception" {
			t.Errorf("Expected title Inception, got %v", movie.Title)
		}
	})

	// [TC-MOVIE-ENTITY-03b] Status provided → uses that status
	t.Run("TC-MOVIE-ENTITY-03b: Custom status applied", func(t *testing.T) {
		req := &CreateMovieRequest{
			Title:    "Matrix",
			Duration: 136,
			Status:   "SHOWING",
		}
		movie := req.ToEntity()
		if movie.Status != MovieStatusShowing {
			t.Errorf("Expected status SHOWING, got %v", movie.Status)
		}
	})
}

// ─────────────────────────────────────────────────────────────
// TC-MOVIE-ENTITY-04  ToMovieResponse()
// ─────────────────────────────────────────────────────────────

func TestToMovieResponse(t *testing.T) {
	// [TC-MOVIE-ENTITY-04a] Correctly converts entity to response DTO
	t.Run("TC-MOVIE-ENTITY-04a: Convert entity to response", func(t *testing.T) {
		movie := &Movie{
			Id:          "m-1",
			Title:       "Test Movie",
			Director:    "Director A",
			Duration:    90,
			Status:      MovieStatusShowing,
			MovieGenres: []*MovieGenre{},
		}
		resp := ToMovieResponse(movie)
		if resp.Id != "m-1" {
			t.Errorf("Expected Id m-1, got %v", resp.Id)
		}
		if resp.Title != "Test Movie" {
			t.Errorf("Expected Title 'Test Movie', got %v", resp.Title)
		}
		if resp.Status != string(MovieStatusShowing) {
			t.Errorf("Expected status SHOWING, got %v", resp.Status)
		}
	})
}

// ─────────────────────────────────────────────────────────────
// TC-MOVIE-ENTITY-05  ToMoviesResponse() — pagination
// ─────────────────────────────────────────────────────────────

func TestToMoviesResponse(t *testing.T) {
	// [TC-MOVIE-ENTITY-05a] Correct total_pages via ceiling division
	t.Run("TC-MOVIE-ENTITY-05a: Correct pagination metadata", func(t *testing.T) {
		movies := []*Movie{
			{Id: "m1", Title: "A", Duration: 100, Status: MovieStatusUpcoming, MovieGenres: []*MovieGenre{}},
			{Id: "m2", Title: "B", Duration: 120, Status: MovieStatusShowing, MovieGenres: []*MovieGenre{}},
		}
		resp := ToMoviesResponse(movies, 1, 10, 25)
		if resp.Meta.TotalPages != 3 {
			t.Errorf("Expected 3 total pages, got %v", resp.Meta.TotalPages)
		}
		if resp.Meta.Total != 25 {
			t.Errorf("Expected total 25, got %v", resp.Meta.Total)
		}
		if len(resp.Movies) != 2 {
			t.Errorf("Expected 2 movies, got %v", len(resp.Movies))
		}
	})

	// [TC-MOVIE-ENTITY-05b] Total = 0 → total_pages = 1 (not 0)
	t.Run("TC-MOVIE-ENTITY-05b: Zero total gives 1 page", func(t *testing.T) {
		resp := ToMoviesResponse([]*Movie{}, 1, 10, 0)
		if resp.Meta.TotalPages != 1 {
			t.Errorf("Expected 1 total page for empty list, got %v", resp.Meta.TotalPages)
		}
	})
}
