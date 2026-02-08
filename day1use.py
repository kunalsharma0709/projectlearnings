#here we will learn  that how  concepts of day1.py can be used in our projects


#actual flow of the application 
#Voice → Audio Signal → NumPy Array
    #   → Features → Emotion Detection
    #   → Translation → Emotion Control
    #   → Voice Output


#1 np.array/np.asarray
#it is used when we will record or load the audio
#ml model accept numpyarrays only
import numpy as np
# audio_signal=["yo whatsup"] //is in form of the signal
# audio=np.asarray(audio_signal)


#np.arange
#it is used for time indexing in audio signals
#help visualize or segment audio
# t=np.arange(len(audio)) / sample_rate

#np.zeroes/np.ones
#real use feature storage (pitch,energy,mfcc)
# features=np.zeroes((num_frames,num_features))

#shape and reshape
#shape we can find the number of features of the voice

#reshape we can visualize the number of features of the voice



#example of reshape as it is important

# arr1=np.array([1,2,3,4,5,6,7,8])
# arr2=arr1.reshape((2,2,2))
# print(arr2)


#example of concatinate as it is also important
# arr1=np.array([[1,2,3,4],[5,8,9,2]])
# arr2=np.array([[5,6,7,8]])
# print(arr1.shape)
# print(arr2.shape)
#here the number of colums are same so we will concatinate row wise
#axis=0 -> rows
#axis=1 -> column
# arr3=np.concatenate((arr1,arr2),axis=0)
# print(arr3)

#example 2 for this
# arr1=np.array([[1,2,3],[4,5,6]])
# arr2=np.array([[23,44],[44,55]])
# print(arr1.shape)
# print(arr2.shape)

# arr3=np.concatenate((arr1,arr2),axis=1)
# print(arr3)






