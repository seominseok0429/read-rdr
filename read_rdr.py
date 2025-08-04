        with gzip.open(load_path,'rb') as f:
            radardata = np.frombuffer(f.read(),dtype = np.int16)
        radardata = radardata[512:]
        radardata = radardata.reshape(2881, 2305)  # radar 1440km x 1152km
        radardata = np.flip(radardata, axis=0)
