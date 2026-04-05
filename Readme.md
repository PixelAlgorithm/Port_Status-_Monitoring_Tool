# Port Status Monitoring Tool (POX Controller)

## 👤 Student Details
- **Name:** Prajwal M  
- **Username:** PixelAlgorithm  
- **SRN:** PES2UG24CS910  

---

## 📌 Problem Statement
Design and implement a Port Status Monitoring Tool using a POX controller that:
- Monitors switch port status (UP/DOWN)
- Detects port failures
- Logs status changes
- Blocks traffic from specific ports (Port 1)
- Drops traffic when a port goes DOWN
- Allows traffic on other ports

---

## ⚙️ Features
- Real-time port status monitoring  
- Traffic control using OpenFlow rules  
- Automatic blocking of faulty ports  
- Flow rule installation (DROP / FLOOD)  
- Failure simulation using Mininet  
- Packet-level analysis using Wireshark  

---

## 🛠️ Setup Instructions

### 1. Start POX Controller
```bash
cd ~/pox
./pox.py log.level --DEBUG openflow.of_01 port_monitor
```

### 2. Start Mininet
```bash
sudo mn --controller=remote,ip=127.0.0.1,port=6633 --topo=single,3 --switch=ovsk
```

### 3. Generate Traffic
```bash
pingall
h2 ping h3
h1 ping h2
```

### 4. Simulate Failure
```bash
link s1 h1 down
```

### 5. View Flow Table
```bash
sudo ovs-ofctl dump-flows s1
```

---

## 🧠 Controller Logic
- Detects port status using `_handle_PortStatus`  
- Maintains dictionary of port states (UP/DOWN)  
- Drops traffic if:
  - Port = 1 OR  
  - Port status = DOWN  
- Allows traffic otherwise using FLOOD  
- Installs flow rules dynamically  

---

## 📊 Proof of Execution

---

### 🔹 1. Controller Initialization and Switch Connection

**What it shows:** POX controller successfully started and the switch has connected to the controller.

![Controller Initialization and Switch Connection](images/Controller%20Initialization%20and%20Switch%20Connection.png)

---

### 🔹 2. Allowed Traffic Between Hosts (h2 to h3)

**What it shows:** h2 → h3 communication works normally — pings are successful.

#### 🖥️ Terminal Screenshot

![Allowed Traffic Between Hosts (h2 to h3)](images/%20Allowed%20Traffic%20Between%20Hosts%20(h2%20to%20h3).png)

#### 🔬 Wireshark Analysis

**What it shows:** ICMP packets flowing successfully between h2 and h3, captured in Wireshark.

![Allowed Traffic Between Hosts (h2 to h3) – Wireshark](images/Allowed%20Traffic%20Between%20Hosts%20(h2%20to%20h3)%20%E2%80%93%20Wireshark.png)

#### 📈 Traffic Statistics (Alternative View)

**What it shows:** Alternate perspective / statistics for the allowed traffic between h2 and h3.

![Allowed Traffic Statistics (h2 to h3) - 2](images/Allowed%20Traffic%20Statistics%20(h2%20to%20h3)%20-%202.png)

---

### 🔹 3. Blocked Traffic Scenario (h1 to h2)

**What it shows:** h1 traffic is blocked by the controller since h1 is connected on Port 1 which is set to DROP.

#### 🖥️ Terminal Screenshot

![Blocked Traffic Scenario (h1 to h2)](images/Blocked%20Traffic%20Scenario%20(h1%20to%20h2).png)

#### 📈 Traffic Statistics (Alternative View)

**What it shows:** Alternate perspective / statistics confirming the blocked traffic between h1 and h2.

![Blocked Traffic Statistics (h1 to h2)-2](images/Blocked%20Traffic%20Statistics%20(h1%20to%20h2)-2.png)

---

### 🔹 4. Controller Log — Traffic Blocking Enforcement

**What it shows:** Controller logs confirming that the blocking policy is being enforced for Port 1 traffic.

![Controller Log Showing Traffic Blocking Enforcement](images/Controller%20Log%20Showing%20Traffic%20Blocking%20Enforcement.png)

---

### 🔹 5. Port Status Detection and Controller Policy Execution

**What it shows:** Controller detecting port status events and applying the corresponding policy (DROP/FLOOD) dynamically.

![Port Status Detection and Controller Policy Execution](images/Port%20Status%20Detection%20and%20Controller%20Policy%20Execution.png)

---

### 🔹 6. Port Down Event and Failure Scenario

**What it shows:** The link between s1 and h1 is brought down simulating a port failure; controller responds accordingly.

#### 🖥️ Terminal Screenshot

![Port Down Event and Failure Scenario](images/Port%20Down%20Event%20and%20Failure%20Scenario.png)

#### 🔬 Wireshark Analysis

**What it shows:** No ICMP packets are flowing after the port goes DOWN — Wireshark confirms traffic is dropped.

![Port Down Event and Failure Scenario – Wireshark](images/Port%20Down%20Event%20and%20Failure%20Scenario%20%E2%80%93%20Wireshark.png)

---

### 🔹 7. Network Unreachable After Port Down

**What it shows:** After the port goes DOWN, pings to h1 fail with "Network Unreachable", confirming DROP rule is active.

![Network Unreachable After Port Down](images/Network%20Unreachable%20After%20Port%20Down.png)

---

### 🔹 8. Flow Table Entries (Match–Action Rules)

**What it shows:** OpenFlow flow table dump from switch s1, showing DROP rule for Port 1 and FLOOD for other ports.

![Flow Table Entries (Match–Action Rules)](images/Flow%20Table%20Entries%20(Match%E2%80%93Action%20Rules).png)

---

## ✅ Test Scenarios Covered
- Allowed vs Blocked Traffic  
- Normal vs Failure (Port Down)  
- Flow rule validation  
- Packet-level verification (Wireshark)  

---

## 📚 References
- POX Controller Documentation  
- Mininet Documentation  
- OpenFlow Specification  
- Wireshark Documentation  