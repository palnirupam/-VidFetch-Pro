"""
Proxy Setup Tool for VidFetch Pro

This tool helps you configure proxies to bypass YouTube IP blocks.
"""

import sys
from proxy_manager import get_proxy_manager


def print_banner():
    """Print tool banner."""
    print("=" * 60)
    print("  VidFetch Pro - Proxy Setup Tool")
    print("=" * 60)
    print()


def print_menu():
    """Print main menu."""
    print("\nProxy Management Options:")
    print("  1. Add a proxy")
    print("  2. Remove a proxy")
    print("  3. List all proxies")
    print("  4. Check proxy health")
    print("  5. Test with free proxies")
    print("  6. Clear all proxies")
    print("  0. Exit")
    print()


def add_proxy():
    """Add a new proxy."""
    print("\n--- Add Proxy ---")
    print("Enter proxy details (or press Enter to cancel)")
    
    proxy_url = input("Proxy URL (e.g., proxy.example.com:8080): ").strip()
    if not proxy_url:
        print("❌ Cancelled")
        return
    
    print("\nProtocol options:")
    print("  1. HTTP")
    print("  2. HTTPS")
    print("  3. SOCKS5")
    
    protocol_choice = input("Select protocol (1-3, default: 1): ").strip() or "1"
    
    protocol_map = {
        "1": "http",
        "2": "https",
        "3": "socks5"
    }
    
    protocol = protocol_map.get(protocol_choice, "http")
    
    manager = get_proxy_manager()
    manager.add_proxy(proxy_url, protocol)
    
    print(f"\n✅ Proxy added: {protocol}://{proxy_url}")


def remove_proxy():
    """Remove a proxy."""
    manager = get_proxy_manager()
    stats = manager.get_proxy_stats()
    
    if stats['total'] == 0:
        print("\n❌ No proxies configured")
        return
    
    print("\n--- Remove Proxy ---")
    print("Configured proxies:")
    
    for i, proxy in enumerate(stats['proxies'], 1):
        status = "✅" if proxy['healthy'] else "❌"
        print(f"  {i}. {status} {proxy['protocol']}://{proxy['url']}")
    
    choice = input("\nEnter proxy number to remove (or 0 to cancel): ").strip()
    
    try:
        index = int(choice) - 1
        if 0 <= index < len(stats['proxies']):
            proxy_url = stats['proxies'][index]['url']
            manager.remove_proxy(proxy_url)
            print(f"\n✅ Proxy removed: {proxy_url}")
        elif choice == "0":
            print("❌ Cancelled")
        else:
            print("❌ Invalid choice")
    except ValueError:
        print("❌ Invalid input")


def list_proxies():
    """List all configured proxies."""
    manager = get_proxy_manager()
    stats = manager.get_proxy_stats()
    
    print("\n--- Proxy List ---")
    
    if stats['total'] == 0:
        print("❌ No proxies configured")
        print("\nTo add a proxy, select option 1 from the menu")
        return
    
    print(f"Total proxies: {stats['total']}")
    print(f"Healthy: {stats['healthy']}")
    print(f"Unhealthy: {stats['unhealthy']}")
    print(f"Current: #{stats['current_index'] + 1}")
    print()
    
    for i, proxy in enumerate(stats['proxies'], 1):
        status = "✅ Healthy" if proxy['healthy'] else "❌ Unhealthy"
        failures = proxy.get('failures', 0)
        current = " (CURRENT)" if i - 1 == stats['current_index'] else ""
        
        print(f"{i}. {status} - {proxy['protocol']}://{proxy['url']}{current}")
        if failures > 0:
            print(f"   Failures: {failures}")


def check_health():
    """Check health of all proxies."""
    manager = get_proxy_manager()
    stats = manager.get_proxy_stats()
    
    if stats['total'] == 0:
        print("\n❌ No proxies configured")
        return
    
    print("\n--- Checking Proxy Health ---")
    print("This may take a few seconds...\n")
    
    manager.check_all_proxies()
    
    print("\n✅ Health check complete")


def setup_free_proxies():
    """Setup with free public proxies (for testing)."""
    print("\n--- Free Proxy Setup ---")
    print("⚠️  WARNING: Free proxies are often slow and unreliable")
    print("⚠️  For best results, use a paid VPN or proxy service")
    print()
    
    confirm = input("Continue with free proxies? (y/n): ").strip().lower()
    
    if confirm != 'y':
        print("❌ Cancelled")
        return
    
    # List of free public proxies (these change frequently)
    free_proxies = [
        ("proxy.example.com", "8080", "http"),
        # Add more free proxies here
    ]
    
    print("\n⚠️  Note: Free proxy list is empty by default")
    print("You can find free proxies at:")
    print("  • https://www.proxy-list.download/")
    print("  • https://free-proxy-list.net/")
    print("  • https://www.sslproxies.org/")
    print()
    print("Add them manually using option 1 from the main menu")


def clear_all_proxies():
    """Clear all configured proxies."""
    manager = get_proxy_manager()
    stats = manager.get_proxy_stats()
    
    if stats['total'] == 0:
        print("\n❌ No proxies configured")
        return
    
    print("\n--- Clear All Proxies ---")
    print(f"⚠️  This will remove all {stats['total']} configured proxies")
    
    confirm = input("Are you sure? (yes/no): ").strip().lower()
    
    if confirm == 'yes':
        for proxy in stats['proxies']:
            manager.remove_proxy(proxy['url'])
        print("\n✅ All proxies cleared")
    else:
        print("❌ Cancelled")


def main():
    """Main function."""
    print_banner()
    
    print("This tool helps you configure proxies to bypass YouTube IP blocks.")
    print()
    print("💡 Recommended Solutions:")
    print("  1. Use a VPN service (NordVPN, ExpressVPN, etc.)")
    print("  2. Use your mobile hotspot (different IP)")
    print("  3. Wait 15-20 minutes for YouTube to unblock your IP")
    print("  4. Configure a proxy server")
    
    while True:
        print_menu()
        choice = input("Select an option (0-6): ").strip()
        
        if choice == "1":
            add_proxy()
        elif choice == "2":
            remove_proxy()
        elif choice == "3":
            list_proxies()
        elif choice == "4":
            check_health()
        elif choice == "5":
            setup_free_proxies()
        elif choice == "6":
            clear_all_proxies()
        elif choice == "0":
            print("\n👋 Goodbye!")
            break
        else:
            print("\n❌ Invalid option. Please try again.")
    
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user. Goodbye!")
        sys.exit(0)
