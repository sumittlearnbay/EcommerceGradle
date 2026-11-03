package com.servicenow.itsm.incident.dto;

public class IncidentQueryCriteria {

    private String state;
    private String priority;
    private String category;
    private String assignmentGroup;
    private String assignedTo;
    private Integer limit = 10;
    private Integer offset = 0;

    public String getState() {
        return state;
    }

    public void setState(String state) {
        this.state = state;
    }

    public String getPriority() {
        return priority;
    }

    public void setPriority(String priority) {
        this.priority = priority;
    }

    public String getCategory() {
        return category;
    }

    public void setCategory(String category) {
        this.category = category;
    }

    public String getAssignmentGroup() {
        return assignmentGroup;
    }

    public void setAssignmentGroup(String assignmentGroup) {
        this.assignmentGroup = assignmentGroup;
    }

    public String getAssignedTo() {
        return assignedTo;
    }

    public void setAssignedTo(String assignedTo) {
        this.assignedTo = assignedTo;
    }

    public Integer getLimit() {
        return limit != null && limit > 0 ? limit : 10;
    }

    public void setLimit(Integer limit) {
        this.limit = limit;
    }

    public Integer getOffset() {
        return offset != null && offset >= 0 ? offset : 0;
    }

    public void setOffset(Integer offset) {
        this.offset = offset;
    }

    public String buildEncodedQuery() {
        StringBuilder sb = new StringBuilder();
        if (state != null && !state.isBlank()) {
            sb.append("state=").append(state).append("^");
        }
        if (priority != null && !priority.isBlank()) {
            sb.append("priority=").append(priority).append("^");
        }
        if (category != null && !category.isBlank()) {
            sb.append("category=").append(category).append("^");
        }
        if (assignmentGroup != null && !assignmentGroup.isBlank()) {
            sb.append("assignment_group=").append(assignmentGroup).append("^");
        }
        if (assignedTo != null && !assignedTo.isBlank()) {
            sb.append("assigned_to=").append(assignedTo).append("^");
        }
        if (sb.length() > 0 && sb.charAt(sb.length() - 1) == '^') {
            sb.setLength(sb.length() - 1);
        }
        return sb.toString();
    }
}
