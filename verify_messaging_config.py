import json
import os

def check_file(filepath):
    print(f"Checking {filepath}...")
    if not os.path.exists(filepath):
        print(f"❌ File not found: {filepath}")
        return None
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"✅ Valid JSON")
        return data
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON in {filepath}: {e}")
        return None

def verify_ids(items, id_field='id'):
    ids = [item.get(id_field) for item in items]
    duplicates = {x for x in ids if ids.count(x) > 1}
    
    if duplicates:
        print(f"❌ Duplicate IDs found: {duplicates}")
    else:
        print(f"✅ No duplicate IDs found ({len(ids)} items)")
    
    return set(ids)

def main():
    base_dir = r"C:\Users\Lenovo\agent"
    fcm_path = os.path.join(base_dir, "fcm_config.json")
    iam_path = os.path.join(base_dir, "in_app_messages.json")

    # Verify FCM Config
    fcm_data = check_file(fcm_path)
    if fcm_data:
        notifications = fcm_data.get('notifications', [])
        print(f"\nVerifying FCM Notifications...")
        fcm_ids = verify_ids(notifications)
        
        expected_prefixes = ['S-NUR', 'S-ACT', 'NUR', 'LNCH', 'B-', 'S-', 'TX-', 'ACT-']
        missing_prefixes = []
        found_prefixes = set()
        for i in fcm_ids:
            for p in expected_prefixes:
                if i.startswith(p):
                    found_prefixes.add(p)
        
        # Check specific new IDs presence
        required_ids = [
            'S-NUR-01', 'S-ACT-01', 'NUR-03', 'LNCH-01'
        ]
        missing = [rid for rid in required_ids if rid not in fcm_ids]
        if missing:
             print(f"❌ Missing required IDs: {missing}")
        else:
             print(f"✅ All sample required IDs present")

    # Verify IAM Config
    iam_data = check_file(iam_path)
    if iam_data:
        messages = iam_data.get('in_app_messages', [])
        print(f"\nVerifying In-App Messages...")
        iam_ids = verify_ids(messages)
        
        required_iam = ['IAM-S01', 'IAM-B05']
        missing_iam = [rid for rid in required_iam if rid not in iam_ids]
        if missing_iam:
            print(f"❌ Missing required IAM IDs: {missing_iam}")
        else:
            print(f"✅ All sample required IAM IDs present")

if __name__ == "__main__":
    main()
