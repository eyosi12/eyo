package dev.eyosi.taskflow;

import org.junit.jupiter.api.Test;
import java.util.UUID;
import static org.junit.jupiter.api.Assertions.*;

class TaskStoreTest {
    @Test
    void addsAndFindsTask() {
        TaskStore store = new TaskStore();
        Task task = store.add("Prepare report");
        assertEquals("Prepare report", store.find(task.id()).orElseThrow().title());
    }

    @Test
    void updatesStatusAtomically() {
        TaskStore store = new TaskStore();
        Task task = store.add("Run tests");
        assertTrue(store.updateStatus(task.id(), Task.Status.COMPLETED));
        assertEquals(Task.Status.COMPLETED, store.find(task.id()).orElseThrow().status());
    }

    @Test
    void returnsFalseForMissingTask() {
        assertFalse(new TaskStore().updateStatus(UUID.randomUUID(), Task.Status.FAILED));
    }
}
