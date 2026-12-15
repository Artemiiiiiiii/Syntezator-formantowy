import numpy as np
import random as r



class source_sig:

    def __init__(self,amp,per0,O_tim,T_tim):
        self.Amp=amp#amplitude of gloattl signal
        self.Period0=per0#  [s] okres pulsu
        self.Open_time=O_tim#part of pulse period when glottis is open
        self.Transition_time=T_tim#part of pulse period when glottis opens/closes
        self.tp=0.
        
        self.ros_out=0
        self.noise_out=0
        
        #previous noise sampls
        self.prev_nois=[0,0]
        self.prev_nois_out=[0,0]

        self.comb_out=0

        self.Ar=0.5
        self.An=0.5#amplitude of noise 
        self.fil_params=[0,0,0]#params for filtering noise: g,a1,a2
        self.noise_range=[0,0]#min, max val for gneration of noise (maybe should add step as well?)



    


    #outputs mixed signal with noise in given ratio
<<<<<<< HEAD
    def ratio_noise_sigr(self, t, fs):
            self.Ros_src(t, fs)

            self.noise_filtered()
            # self.noise()
            # print("ros",self.ros_out)
            # print("noi",self.noise_out)
            self.comb_out = self.ros_out + self.noise_out# * ((rat))

            return self.comb_out# * self.Amp
=======
    def ratio_noise_sig(self,t,fs):
        self.Ros_src(fs)
        
        self.noise_filtered()
        #self.noise()
        #print("ros",self.ros_out)
        #print("noi",self.noise_out)
        self.comb_out=self.ros_out+self.noise_out#*((rat))
        return self.comb_out            
>>>>>>> 9fd24a5 (dodane A2-A6)


            # get max and min or ros source for range of noise(proabobbly could be done analaticly)
    def get_noise_range(self,fs):
        temp=np.zeros(int(fs*self.Period0*2))
        for i in range(int(fs*self.Period0*2)):
            temp[i]=self.Ros_src(fs)
        self.noise_range[0]=np.min(temp)
        self.noise_range[1]=np.max(temp)

    def reset_noise_filter(self):
        self.prev_nois=[0,0]
        self.prev_nois_out=[0,0]

    #filter noise by coef thtat ate currently set
    def noise_filtered(self):
        temp_noise=self.An*np.random.default_rng().choice(np.arange(self.noise_range[0],self.noise_range[1],1e-3))
        #fil_noise=(unfil_noise-pprev_unfil_noise)*gamma-a1*prev_fil_noise-a2*pprev_fil_noise
        self.noise_out=(temp_noise-self.prev_nois[1])*self.fil_params[0]-self.fil_params[1]*self.prev_nois_out[0]-self.fil_params[2]*self.prev_nois_out[1]
        
        self.prev_nois[1]=self.prev_nois[0]
        self.prev_nois[0]=temp_noise
        
        self.prev_nois_out[1]=self.prev_nois_out[0]
        self.prev_nois_out[0]=self.noise_out



        return self.noise_out
    

    def noise(self):
        self.noise_out=self.An*np.random.default_rng().choice(np.arange(self.noise_range[0],self.noise_range[1],1e-3))
        return self.noise_out









    def incerment_phase(self,per_step):
        freq = (1.0 / self.Period0)+per_step
        self.Period0 = 1.0 / freq        

    def change_phase(self,per_step):
        freq = per_step
        self.Period0 = 1.0 / freq        

    def Ros_src(self,fs):
        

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
        self.ros_out=out
        return out


    def band_pass(self,c_freq,bw,fs):

        norm_bw=2*np.pi*(bw/fs)
        norm_f0=2*np.pi*(c_freq/fs)
        alph=np.cos(norm_f0)
        beta=np.tan(norm_bw/2)

        g=beta/(1+beta)
        a1=-(2*alph)/(1+beta)
        a2=(1-beta)/(1+beta)

        self.fil_params[0]=g
        self.fil_params[1]=a1
        self.fil_params[2]=a2



        return g,a1, a2


