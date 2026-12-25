# Sensor Integration and Beacon Communication

| | |
|---|---|
| Pillar / section | 2.2 |
| Status | Partial. Architecture and software are documented; receiver placement, radio band and test data are pending (register C4, C6) |
| Sources | Manual p. 19, 39–41; [`main.py`](../main.py); Word document notes |

## 1. Sensor selection

Every sensor must be an official MARLIN module <R6>, so "selection" means choosing which official modules to use and where to put them.

**Table 2.2-1 — Sensors used**

| Module | Port | Purpose | Manual description (p. 39–40) |
|---|---|---|---|
| Inertial Sensor Module | S6 | Heading (magnetometer) and rotation (gyro z) | 9-axis IMU: magnetometer, accelerometer, gyroscope |
| Radio Receiver Module | S4 | Beacon signal strength (RSSI) and ID | Receives data from official MARLIN radio products; in Link Lockdown the only such product is the Beacon |

The Brain has 6 Sensor Ports, and our proof of concept uses 2. Both ports are confirmed in [main.py:16–17](../main.py:16).

## 2. Communication architecture

The Beacon contains a radio and a battery and **broadcasts to every MARLIN Radio Receiver Module**. The manual's intended approach is to navigate *"by moving in the direction where the Beacon strength increases"* (Beacon definition, p. 19).

- **Placement and tether.** The Beacon is placed at random along the Centerline. Event Partners may tether it with a cord shorter than 1 m and a weight of up to 300 g (p. 19).
- **Our robot's link to the Beacon is receive-only.** It reads `rssi` (dBm, negative, closer to 0 is stronger) and `beacon_id`.
- **Radio band, modulation and data rate:** not stated in the manual **[U]**. The team calls the receiver "LoRa"; that it actually uses the LoRa protocol is **[I]** (register C4).

## 3. Hardware placement

- **Team design note** (Word document): *"LoRA sensor should be at the front of the bot so it can detect direction strongest signal from."*
- **Actual mounting position on the V1.1.3 assembly:** **[U]**, register C4.

## 4. Signal processing in software

How the scan works is covered in [software_architecture.md §4.2](software_architecture.md#42-beacon-direction-finding-rssi-scan). In summary:
1. The robot rotates through 360°, measured by integrating the gyro.
2. It samples RSSI against the compass heading.
3. It turns to the heading with the strongest sample.

A median-of-9 filter per heading exists in the code but is commented out.

Planned but not active ([main.py:275–281](../main.py:275)):
- `move()`: drive forward while RSSI is above a threshold of −100 or −90 dBm.
- A proximity check: `beacon_id == 7 and rssi > −90`.

## 5. Testing

| Test | Status |
|---|---|
| RSSI vs distance in the pool | **[U]** |
| Scan repeatability (best heading vs true bearing) | **[U]** |
| Effect of wire geometry | Qualitative observation only. See [wire_configuration_experimentation.md](wire_configuration_experimentation.md) |

## 6. Problems and responses

| Problem | Response | Evidence |
|---|---|---|
| Weak or unstable connectivity with the Beacon | Bending or raising the receiver lead, then coiling it | Team report (brief); see wire experiment doc |
| Noisy single-sample RSSI | Median filter drafted (commented out) | [main.py:129–139](../main.py:129) |
