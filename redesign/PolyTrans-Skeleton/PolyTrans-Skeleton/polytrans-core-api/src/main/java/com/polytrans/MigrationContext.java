package com.polytrans;

import java.nio.file.Path;
import java.util.Collections;
import java.util.HashMap;
import java.util.Map;

public class MigrationContext {

    private final Path projectRoot;
    private final String sourceProfile;
    private final String targetProfile;
    private final Map<String, String> metadata;

    public MigrationContext(
            Path projectRoot,
            String sourceProfile,
            String targetProfile,
            Map<String, String> metadata) {

        if (projectRoot == null) {
            throw new IllegalArgumentException("Project root cannot be null");
        }

        if (sourceProfile == null || sourceProfile.isBlank()) {
            throw new IllegalArgumentException("Source profile cannot be blank");
        }

        if (targetProfile == null || targetProfile.isBlank()) {
            throw new IllegalArgumentException("Target profile cannot be blank");
        }

        this.projectRoot = projectRoot;
        this.sourceProfile = sourceProfile;
        this.targetProfile = targetProfile;

        this.metadata = metadata == null
                ? Collections.emptyMap()
                : Collections.unmodifiableMap(new HashMap<>(metadata));
    }

    public Path projectRoot() {
        return projectRoot;
    }

    public String sourceProfile() {
        return sourceProfile;
    }

    public String targetProfile() {
        return targetProfile;
    }

    public Map<String, String> metadata() {
        return metadata;
    }
}