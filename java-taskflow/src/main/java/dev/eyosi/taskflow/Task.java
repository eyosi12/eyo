package dev.eyosi.taskflow;

import java.time.Instant;
import java.util.UUID;

public record Task(UUID id, String title, Status status, Instant createdAt) {
    public enum Status { PENDING, RUNNING, COMPLETED, FAILED }

    public Task {
        if (id == null || title == null || title.isBlank() || status == null || createdAt == null) {
            throw new IllegalArgumentException("Task fields must be present and title must not be blank");
        }
    }

    public static Task create(String title) {
        return new Task(UUID.randomUUID(), title.trim(), Status.PENDING, Instant.now());
    }

    public Task withStatus(Status next) {
        return new Task(id, title, next, createdAt);
    }
}
