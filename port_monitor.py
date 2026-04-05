# --------------------------------------------------
# Port Status Monitoring Tool (using POX Controller)
# Name: Prajwal M
# Username: PixelAlgorithm
# SRN: PES2UG24CS910
# Description:
# - Monitors port status (UP/DOWN)
# - Blocks traffic from port 1
# - Drops traffic if port is DOWN
# - Allows traffic on other ports (flooding)
# --------------------------------------------------

from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()


class PortMonitor(object):
    def __init__(self, connection):
        self.connection = connection
        self.port_status = {}  #track port states (UP/DOWN)
        connection.addListeners(self)
        # Log when switch connects to controller
        log.info("Switch %s connected", connection.dpid)

    # -----------------------------------
    # Handle Port Status Changes
    # -----------------------------------
    def _handle_PortStatus(self, event):
        port_no = event.ofp.desc.port_no

        # Port added (comes UP)
        if event.ofp.reason == of.OFPPR_ADD:
            self.port_status[port_no] = "UP"
            log.info("Port %s is UP", port_no)

        # Port removed (goes DOWN)
        elif event.ofp.reason == of.OFPPR_DELETE:
            self.port_status[port_no] = "DOWN"
            log.info("Port %s is DOWN", port_no)

        # Port modified (admin up/down)
        elif event.ofp.reason == of.OFPPR_MODIFY:
            if event.ofp.desc.config & of.OFPPC_PORT_DOWN:
                self.port_status[port_no] = "DOWN"
                log.info("Port %s administratively DOWN", port_no)
            else:
                self.port_status[port_no] = "UP"
                log.info("Port %s administratively UP", port_no)

    # -----------------------------------
    # Handle Incoming Packets (PacketIn)
    # -----------------------------------
    def _handle_PacketIn(self, event):
        in_port = event.port

        # Drop traffic from port 1 OR if port is DOWN
        if in_port == 1 or self.port_status.get(in_port) == "DOWN":
            log.info("Blocking traffic from port %s", in_port)

            # Install DROP flow rule
            msg = of.ofp_flow_mod()
            msg.match.in_port = in_port
            msg.priority = 100  # Higher priority for drop
            self.connection.send(msg)
            return

        # Allow traffic (flood to all ports)
        log.info("Allowing traffic from port %s", in_port)

        msg = of.ofp_flow_mod()
        msg.match.in_port = in_port
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        msg.priority = 10

        self.connection.send(msg)

# -----------------------------------
# Launch Function
# -----------------------------------
def launch():
    # Called when a switch connects
    def start_switch(event):
        log.info("Controlling switch %s", event.connection.dpid)
        PortMonitor(event.connection)

    core.openflow.addListenerByName("ConnectionUp", start_switch)