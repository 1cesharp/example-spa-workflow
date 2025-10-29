import json

# Calendar ID
CALENDAR_ID = "f95c6d6399b3719e54146d2a800f37df815be9881ca03f81bfae5b5e3031a8ad@group.calendar.google.com"

print("Loading workflow...")
with open('C:/Test/claude/workflow_updated.json', 'r') as f:
    workflow = json.load(f)

# Update calendar nodes with the actual Calendar ID
calendar_nodes_updated = 0
for node in workflow['nodes']:
    # Check if this is a calendar node
    if 'calendar' in node.get('parameters', {}):
        # Get the current calendar value
        calendar_param = node.get('parameters', {}).get('calendar', {})

        # If it has "value" key with "REPLACE ME", update it
        if isinstance(calendar_param, dict):
            current_value = calendar_param.get('value', '')
            if 'REPLACE ME' in str(current_value):
                # Update the value
                node['parameters']['calendar']['value'] = f"={CALENDAR_ID}"
                calendar_nodes_updated += 1
                print(f"[OK] Updated node: {node['name']}")

print(f"\nTotal calendar nodes updated: {calendar_nodes_updated}")

# Save the updated workflow
print("Saving updated workflow...")
with open('C:/Test/claude/workflow_updated.json', 'w') as f:
    json.dump(workflow, f)

print("[OK] Workflow saved with Calendar ID configured!")
