# #Import the .wav audio
# f = 'Drone1.wav'
# #s = sampling (int)
# #a = audio signal (numpy array)
# s,a = wavfile.read(f)
# print('Sampling Rate:',s)
# print('Audio Shape:',np.shape(a))

##importing required modules
from scipy.io import wavfile
import matplotlib.pyplot as plt
import numpy as np
import argparse
import statistics

parser = argparse.ArgumentParser()
parser.add_argument("--input","-i",required=True)
parser.add_argument("--output","-o",required=True)
parser.add_argument("--time","-t", type=int)
parser.add_argument("--average","-a", action="store_true")

args = parser.parse_args()

input_file = args.input
output_file = args.output
sample_time = 1
if args.time:
    sample_time = args.time

average = False
if args.average:
    average = True

##reading the sample audio rate and the data
rate, data = wavfile.read(input_file)
print(f"number of channels = {data}")
length = data.shape[0] / rate # seconds on float

amps = data[:, 1].tolist()
#dbs =  20 * np.log10(np.abs(amps))
dbs = np.abs(amps)
values = []
with open(output_file,"w") as f: 
    for i in range(0,data.shape[0],rate*sample_time):
        if average:
            value = statistics.fmean(dbs[i:i+rate*sample_time])
        else:
            value = max(dbs[i:i+rate*sample_time])
        values.append(value)
        f.write(str(i//rate))
        f.write(",")
        f.write(str(value))
        f.write("\n")
    # for a in dbs:
    #     f.write(str(a))
    #     f.write("\n")

print(f"length = {length}s")
## plotting the audio time and amplitude
# time = np.linspace(0., length, data.shape[0])
# plt.plot(time, data, label="Audio")
# plt.legend()
# plt.xlabel("Time [s]")
# plt.ylabel("Amplitude")
# plt.show()

