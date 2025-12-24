import subprocess
import re

def get_wifi_profiles():
    """Get list of all saved WiFi profiles"""
    try:
        # Run command to get all WiFi profiles
        profiles_data = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles'], 
                                                encoding='utf-8', 
                                                errors='ignore')
        
        # Extract profile names using regex
        profile_names = re.findall(r'All User Profile\s*:\s*(.*)', profiles_data)
        return profile_names
    except subprocess.CalledProcessError as e:
        print(f"Error getting WiFi profiles: {e}")
        return []

def get_wifi_password(profile_name):
    """Get password for a specific WiFi profile"""
    try:
        # Run command to get profile details including password
        profile_data = subprocess.check_output(['netsh', 'wlan', 'show', 'profile', 
                                                profile_name, 'key=clear'], 
                                               encoding='utf-8', 
                                               errors='ignore')
        
        # Extract password from output
        password_match = re.search(r'Key Content\s*:\s*(.*)', profile_data)
        if password_match:
            return password_match.group(1)
        else:
            return "No password found (Open network or password not stored)"
    except subprocess.CalledProcessError:
        return "Error retrieving password"

def main():
    print("=" * 70)
    print("WiFi Password Checker - Scanning for saved WiFi networks...")
    print("=" * 70)
    print()
    
    # Get all WiFi profiles
    profiles = get_wifi_profiles()
    
    if not profiles:
        print("No WiFi profiles found on this device.")
        return
    
    print(f"Found {len(profiles)} saved WiFi network(s):\n")
    
    # Display results in a formatted table
    results = []
    for i, profile in enumerate(profiles, 1):
        profile = profile.strip()
        password = get_wifi_password(profile)
        results.append((profile, password))
        
        print(f"{i}. Network: {profile}")
        print(f"   Password: {password}")
        print("-" * 70)
    
    print()
    print("=" * 70)
    print("Scan Complete!")
    print("=" * 70)
    
    # Save results to a file
    save_option = input("\nDo you want to save these results to a text file? (y/n): ")
    if save_option.lower() == 'y':
        filename = "wifi_passwords.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("WiFi Passwords Report\n")
            f.write("=" * 70 + "\n\n")
            for profile, password in results:
                f.write(f"Network: {profile}\n")
                f.write(f"Password: {password}\n")
                f.write("-" * 70 + "\n")
        print(f"\nResults saved to: {filename}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
    
    input("\nPress Enter to exit...")
