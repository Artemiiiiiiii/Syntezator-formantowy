import numpy as np



class source_sig:

    def __init__(self,amp,per0,O_tim,T_tim):
        self.Amp=amp#amplitude of gloattl signal
        self.Period0=per0#  [s] okres pulsu
        self.Open_time=O_tim#part of pulse period when glottis is open
        self.Transition_time=T_tim#part of pulse period when glottis opens/closes
        self.tp=0.
        

    def incerment_phase(self,per_step):
        freq = (1.0 / self.Period0)+per_step
        self.Period0 = 1.0 / freq        

    def change_phase(self,per_step):
        freq = per_step
        self.Period0 = 1.0 / freq        

    def Ros_src(self,t,fs,dec,fl):
        

        self.tp+=1/(self.Period0*fs)
        if self.tp>=1:
            self.tp-=1

        

        To=self.Period0*fs*self.Open_time#time of period when glottis is open
        Too=To*self.Transition_time
        Tc=To*(1-self.Transition_time)#time of period when glottis is closing 

        if(self.tp<=Too):
            out=0.5*self.Amp*(1-np.cos(np.pi*self.tp/Too))
        elif(self.tp<=To):
            out=self.Amp*np.cos(np.pi*(self.tp-Too)/(2*Tc))
        else:
            out=0

        return out
