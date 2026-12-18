from libreVNA import libreVNA

def main():
    vna = libreVNA('localhost', 19542) 
    vna.cmd(":DEV:CONN")
    vna.cmd(":DEV:MODE VNA")
    vna.cmd(":VNA:SWEEP FREQUENCY")
    vna.cmd(":VNA:STIM:LVL -10")
    vna.cmd(f":VNA:ACQ:IFBW 1500")
    vna.cmd(":VNA:ACQ:AVG 1")
    vna.cmd(f":VNA:ACQ:POINTS 3000")
    vna.cmd(f":VNA:FREQuency:START 100000000")
    vna.cmd(f":VNA:FREQuency:STOP 6000000000")

if __name__ == "__main__":
    main()