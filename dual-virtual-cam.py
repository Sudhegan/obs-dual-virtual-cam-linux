import obspython as s
import subprocess
import threading
import time
#variable declaration 
raw = ""
cam1 = ""
cam2 = ""
tee_copy = None

def script_description():
    return"Dual virtual Cam with v4l2loopback and GStreamer in linux"
def script_properties():
    props = s.obs_properties_create()
# Create user input fields
    s.obs_properties_add_text(props, "input_raw", "Virtual Cam device node Primary", s.OBS_TEXT_DEFAULT)
    s.obs_properties_add_text(props, "input_cam1", "Virtual Cam device node Copy 1", s.OBS_TEXT_DEFAULT)
    s.obs_properties_add_text(props, "input_cam2", "Virtual Cam device node Copy 2", s.OBS_TEXT_DEFAULT)
    return props
#UI part of the setting
def script_update(settings):
    global raw, cam1, cam2
    raw = s.obs_data_get_string(settings, "input_raw")
    cam1 = s.obs_data_get_string(settings, "input_cam1")
    cam2 = s.obs_data_get_string(settings, "input_cam2")
#default settings
def script_defaults(settings):
    s.obs_data_set_default_string(settings, "input_raw", "/dev/video10")
    s.obs_data_set_default_string(settings, "input_cam1", "/dev/video11")
    s.obs_data_set_default_string(settings, "input_cam2", "/dev/video12")
#log outputs
def read_logs(pipe):
    for line in iter(pipe.readline, ''):
        s.script_log(s.LOG_INFO, 'Dual virtualcam: ' + line.strip())
    pipe.close()
#copying virtual cams
def on_event(event):
    global tee_copy
    if event == s.OBS_FRONTEND_EVENT_VIRTUALCAM_STARTED:
        time.sleep(0.5)
        print('Starting cam copy')
        cmd = ["gst-launch-1.0", "-e", "v4l2src", "device=" + raw , "!", "tee", "name=t", "t.", "!", "queue", "!", "v4l2sink", "device=" + cam1, "t.", "!", "queue","!", "v4l2sink", "device=" + cam2]
        tee_copy = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        threading.Thread(target=read_logs, args=(tee_copy.stdout,), daemon=True).start()
#Stop copying cam
    elif event == s.OBS_FRONTEND_EVENT_VIRTUALCAM_STOPPED:
        if tee_copy is not None:
            print('Stoping cam copy')
            tee_copy.terminate()
            tee_copy = None
#call start & stop event on obs event calls
def script_load(settings):
    s.obs_frontend_add_event_callback(on_event)
#script unload on obs exit
def script_unload():
     on_event(s.OBS_FRONTEND_EVENT_VIRTUALCAM_STOPPED)