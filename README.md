# 🔐 Python-Network-Port-Service-Scanner-for-Cybersecurity-Learning

## 📘 Overview

This **Python-based Network Port & Service Scanner** is a simple yet effective tool designed for **cybersecurity education** and **defensive security** learning. It automatically detects your system's IP, scans a predefined range of TCP ports, identifies open ports, performs safe banner grabbing to detect services, and logs the results for further analysis. 

Perfect for **beginners** wanting to learn about **networking** and **ethical hacking**, this scanner provides hands-on experience with port scanning and security practices without needing any external dependencies.

**⚠️ Note:** This tool is strictly for **educational purposes**. It must only be used on systems you own or have explicit permission to scan.

---

## ✨ Features

- **Automatic IP Detection**: Identifies your local system’s IP address without any manual input.
- **Safe TCP Port Scanning**: Scans for open ports in a specified range (default: 1-1024).
- **Banner Grabbing**: Detects basic service information from open ports (e.g., HTTP, SSH).
- **Cross-Platform Compatibility**: Works on **Linux**, **Windows**, and **macOS**.
- **Logging**: Appends results to a `scan_results.txt` file for persistent, non-overwriting logs.
- **Timeout Protection**: Ensures the tool doesn’t freeze due to network timeouts.
- **No External Dependencies**: Built using Python’s **standard library** only, making it lightweight and easy to deploy.

---

## 🚨 Legal & Ethical Disclaimer

- **Scan only systems you own** or have explicit permission to scan.
- **Do not scan public networks** or unauthorized systems.
- **Misuse** of this tool is strictly prohibited, and the developer is not responsible for any damage caused by inappropriate use.
- This tool is intended for **educational, laboratory, and portfolio purposes only**.

---

## 🛠️ Requirements

- **Python 3.8+** (check using `python3 --version`)
- **No external libraries** – this project only uses Python's **standard library**.

---

## 📂 Project Structure

```

network-port-scanner/
├── port_scanner.py        # Main Python script for port scanning
├── scan_results.txt       # Log file where results are saved
└── README.md              # Project documentation (this file)

````

---

## 🚀 Installation & Usage

### 1. Clone the Repository

Clone this repository to your local machine using Git:

```bash
git clone https://github.com/Santhoshsubramani22/Python-Network-Port-Service-Scanner-for-Cybersecurity-Learning.git 
cd Python-Network-Port-Service-Scanner-for-Cybersecurity-Learning
````

### 2. Run the Scanner

Run the port scanner with the following command:

```bash
python3 port.py
```

### 3. View Results

Once the scan completes, you can find the results in the `scan_results.txt` file. The output includes:

* Target IP address
* Port range scanned
* Start and end time of the scan
* List of open ports and the corresponding services
* Total number of open ports found

Example output:

```
[OPEN] Port 22 | Service: SSH-2.0-OpenSSH
[OPEN] Port 80 | Service: HTTP
Total Open Ports: 2
```

---

## 🔍 How It Works

1. **IP Detection**: The tool automatically detects your local system IP address.
2. **Port Scanning**: It scans a predefined range of TCP ports (default 1-1024) using timeouts to prevent freezing.
3. **Service Detection**: Once a port is found open, it performs banner grabbing to identify the service running on that port.
4. **Logging**: All scan results are saved to a file (`scan_results.txt`) for future analysis and learning.

---

## 🔐 Security Best Practices

* **No Exploitation Techniques**: The scanner only detects open ports and grabs banners. It does not attempt any form of exploitation.
* **Non-Aggressive Scanning**: It uses safe and respectful scanning techniques to avoid disrupting the network.
* **No Root/Admin Privileges Required**: The tool works with user-level access only.
* **Timeouts**: Ensures the scanner doesn’t freeze if a connection attempt times out.

---

## 🧪 Recommended Lab Setup

For the best learning experience, set up a **safe testing environment**:

* Run the scanner on a **virtual machine** or in a **local lab** environment.
* Always scan **localhost** or systems that you have explicit permission to test.
* Never run scans on **production systems** or any live network that you do not own.

---

## 🚀 Future Improvements

Here are a few exciting features that are planned for future development:

* **Multi-threaded Scanning**: Improve speed by scanning multiple ports simultaneously (rate-limited).
* **Custom IP & Port Ranges**: Allow users to specify their own IP addresses and port ranges.
* **Enhanced Logging**: Support for logging in **JSON** or **CSV** format for easier integration with other tools.
* **CLI Arguments**: Add flexibility with command-line arguments to control the scan parameters.
* **Graphical User Interface (GUI)**: A user-friendly interface to make the tool more accessible.
* **Integration with IDS/SIEM**: Support for integration with intrusion detection systems (IDS) and security information event management (SIEM) tools.

---

## 🎯 Learning Outcomes

By using this tool, you will gain hands-on experience with:

* **Python socket programming** and networking concepts.
* **Ethical cybersecurity practices**, including safe scanning techniques.
* **Service identification** through banner grabbing.
* **File handling and logging** in Python.

---

## 📜 License

This project is released for **educational purposes only**. You are free to modify and use the code for learning, but **malicious use** is strictly prohibited.

---

## ⭐ Acknowledgments

If you find this project useful, please consider starring the repository to show your support! Feel free to open issues or contribute by submitting pull requests.

---
