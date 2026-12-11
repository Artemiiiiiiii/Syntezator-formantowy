import numpy as np












#dont worry abt it for now arti














#class for storing and calculating f0 fluctuation throughaout word/sentence
#used fujisaki model
#NOTE: cant have varying fs-> need to ajust kl if want to change trakt len during sim
class f0_path:
    #IN: sim_time, accent times adn durs, phraze times and durs
    def __init__(self,time,a,b,g,fs):
        self.f0_func=0 #store f0 path\
        #model paramteres
        self.alph=a
        self.beta=b
        self.gamma=g
        self.fs=fs
    

    #IN: time of sim, 1D array: phrazes timestamps, 2D array: accent timestamps, fb:base f0
    #OUT: 1d array: function of f0 throuhgt simulation time, length of func has to be synchroinzed with 
    # update period in simulation 
    def get_f0(self,sim_tim,accent_time,phrase_time,accent_amp,phraze_amp,Fb):
       
        #define accent and phrase functions
        Gp= lambda t: (self.alph**2)*t*np.exp(-self.alph*t)
        Ga= lambda t: np.minimum(self.gamma,1-(1+self.beta*t)*np.exp(-self.beta*t))


        clamp= lambda t: np.maximum(t,0.)

        #map time to samples
        ste=sim_tim*int(self.fs)
        time=np.linspace(0,sim_tim,ste)

        #map accent and phrases time stamps to fs
        accent_time_fs=accent_time#*self.fs
        phrase_time_fs=phrase_time#*self.fs
        
        
        accent_start=accent_time_fs[0::2].copy()
        accent_end=accent_time_fs[1::2].copy()
        
        #calculate phraze and accent functions
        GA=(accent_amp[:, np.newaxis]*Gp(clamp(time - phrase_time_fs[:, np.newaxis]))).sum(axis=0)
        GP=(phraze_amp[:, np.newaxis]*(Ga(clamp(time-accent_start[:,np.newaxis]))-Ga(clamp(time-accent_end[:,np.newaxis])))).sum(axis=0)
        
        #sum them with base f0
        f0_out=np.log(Fb)+GA+GP

        f0_out=np.exp(f0_out)
#        plt.plot(f0_out)
        return f0_out


    #ajusts to sim step 
    def prepare_f0(self,dec,f0):
        
        self.f0_func=f0[::int(1/dec)]


