"""Internet Speed Test — by Shabd Vyas. Needs: pip install speedtest-cli"""

def test():
    try:
        import speedtest
    except ImportError:
        print("Install first: pip install speedtest-cli"); return
    st = speedtest.Speedtest()
    print("Testing download...")
    download = st.download() / 1_000_000
    print("Testing upload...")
    upload = st.upload() / 1_000_000
    print(f"Download: {download:.2f} Mbps")
    print(f"Upload: {upload:.2f} Mbps")
    print(f"Ping: {st.results.ping:.0f} ms")

if __name__ == "__main__":
    test()
