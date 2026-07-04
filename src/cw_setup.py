import chipwhisperer as cw
import time 

#cw_setup.py
#shared Chipwhisperer setup utilities
# Used by all notebooks and scripts

def init_scope_target():
    try:
        cw.scope().dis()
    except Exception:
        pass
    try:
        cw.target(None).dis()
    except Exception:
        pass
    
    scope=cw.scope()
    target=cw.target(scope)

    scope.default_setup()

    scope.gain.db=30
    scope.adc.samples = 3000
    scope.adc.offset = 0
    scope.clock.clkgen_src = "internal"  #internal CHusky ADC clock
    scope.clock.adc_mul = 4              #typical for AES targets in CW labs
    scope.trigger.triggers = "tio4"
 
    time.sleep(0.1)
 
    reset_target(scope)

    target.flush()

    return scope,target

def reset_target(scope,delay=0.05):
    scope.io.nrst="low" 
    time.sleep(delay)
    scope.io.nrst="high"
    time.sleep(delay)


def set_fixed_key(target,key):
    if len(key) != 16:
        raise ValueError("AES key must be 16 bytes!")
    target.set_key(bytes(key))
 