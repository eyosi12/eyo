package dev.eyosi.taskflow;

import java.util.List;
import java.util.Optional;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

public final class TaskStore {
    private final ConcurrentHashMap<UUID, Task> tasks = new ConcurrentHashMap<>();

    public Task add(String title) {
        Task task = Task.create(title);
        tasks.put(task.id(), task);
        return task;
    }

    public Optional<Task> find(UUID id) {
        return Optional.ofNullable(tasks.get(id));
    }

    public List<Task> all() {
        return tasks.values().stream()
                .sorted((a, b) -> a.createdAt().compareTo(b.createdAt()))
                .toList();
    }

    public boolean updateStatus(UUID id, Task.Status status) {
        return tasks.computeIfPresent(id, (key, current) -> current.withStatus(status)) != null;
    }
}
