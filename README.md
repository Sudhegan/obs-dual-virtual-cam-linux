# OBS Dual Virtual Came for Linux

An OBS Studio Python script that automatically splits your primary OBS Virtual Camera feed into two separate virtual camera devices on Linux using **v4l2loopback** and **GStreamer**.

## Features
- **Automatic Sync:** Starts and stops the secondary virtual camera streams automatically when you toggle the Virtual Camera inside OBS Studio.

- **Configurable Device Nodes:** Customize your primary and duplicated (eg:`/dev/video10`) device paths directly from the OBS Scripts UI.

- **Live Logging:** Pipes GStreamer output directly into the OBS Script Log for easy troubleshooting.

## Prerequisites
- **OS:** Linux Based

- **Kernel Module**
  - **v4l2loopback** kernel module

- **Software:** 
  - OBS Studio (with Python scripting configured)
  
  - GStreamer (**gst-launch-1.0** with **v4l2src**, **tee**, **queue**, and **v4l2sink** plugins)


## Setup & Usage

### 1. Create Virtual Video Devices
Load **v4l2loopback** with three virtual devices (one for OBS's primary output, and two for the duplicated streams) Defaults to **/dev/video10** as primary **/dev/video11** & **/dev/video12** as copy cam streams when using the example conf files in the repo to load the **v4l2loopback** on boot. [v4l2loopback.conf](v4l2loopback.conf) in `/etc/modprobe.d/` & [v4l2loopback-modules-load.conf](v4l2loopback-modules-load.conf) in `/etc/modules-load.d/` (for more details refer [Arch Wiki](https://wiki.archlinux.org/title/Kernel_module#Automatic_module_loading)) which creates the above video devices with names **OBS Raw**, **OBS Cam1**, **OBS Cam2** respectively.

### 2. Add the Script to OBS
1. Save the Python script [dual-virtual-cam.py](dual-virtual-cam.py) in this repo locally
2. Open **OBS Studio** and go to **Tools > Scripts**.
3. Click the **+** button and select **dual-virtual-cam.py**.
4. Verify or update the device nodes in the script settings panel. (Defaults to the value below)
   - **Virtual Cam device node Primary:** `/dev/video10` (must match the device OBS outputs device usually OBS defaults to first v4l2loopback device)
   - **Virtual Cam device node Copy 1:** `/dev/video11` 
   - **Virtual Cam device node Copy 2:** `/dev/video12`

### 3. Run
Click **Start Virtual Camera** in OBS Studio. After a brief 0.5-second initialization delay, your feed will be mirrored to both `/dev/video11` and `/dev/video12` for use across multiple applications simultaneously.

## Troubleshooting
- **View Logs:** Open **Tools > Scripts > Script Log** in OBS to view real-time status messages and GStreamer errors.
