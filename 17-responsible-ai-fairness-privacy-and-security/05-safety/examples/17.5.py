scores = [.1,.45,.55,.9]
automated = [s for s in scores if s<.3 or s>.7]
print("automated",len(automated),"of",len(scores))
power_watts, hours, factor = 100.,2.,.4
energy_kwh = power_watts/1000*hours
print(energy_kwh,energy_kwh*factor)
