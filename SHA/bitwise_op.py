def bitwise_and(a, b):
    """Perform bitwise AND operation"""
    return a & b

def bitwise_or(a, b):
    """Perform bitwise OR operation"""
    return a | b

def bitwise_xor(a, b):
    """Perform bitwise XOR operation"""
    return a ^ b

def bitwise_not(a, bits=32):
    """Perform bitwise NOT operation (for 32-bit values)"""
    return (~a) & ((1 << bits) - 1)

def left_rotate(value, shift, bits=32):
    """
    Perform left circular shift (rotation)
    value: number to rotate
    shift: number of positions to rotate
    bits: bit width (default 32 for SHA-1)
    """
    shift = shift % bits  # Handle shifts larger than bit width
    mask = (1 << bits) - 1  # Create bit mask
    return ((value << shift) | (value >> (bits - shift))) & mask

# Test function
def test_bitwise_operations():
    print("=" * 60)
    print("BITWISE OPERATIONS VERIFICATION")
    print("=" * 60)
    
    # Test values
    a = 0b11010010  # 210 in decimal
    b = 0b10110101  # 181 in decimal
    
    print(f"\nTest Values:")
    print(f"a = {a:08b} ({a})")
    print(f"b = {b:08b} ({b})")
    
    # Test AND
    result_and = bitwise_and(a, b)
    print(f"\n1. AND Operation:")
    print(f"   a & b = {result_and:08b} ({result_and})")
    
    # Test OR
    result_or = bitwise_or(a, b)
    print(f"\n2. OR Operation:")
    print(f"   a | b = {result_or:08b} ({result_or})")
    
    # Test XOR
    result_xor = bitwise_xor(a, b)
    print(f"\n3. XOR Operation:")
    print(f"   a ^ b = {result_xor:08b} ({result_xor})")
    
    # Test NOT
    result_not = bitwise_not(a, 8)
    print(f"\n4. NOT Operation (8-bit):")
    print(f"   ~a = {result_not:08b} ({result_not})")
    
    # Test Left Rotate - Example from SHA-1
    print("\n" + "=" * 60)
    print("LEFT CIRCULAR SHIFT (ROTATE) - SHA-1 EXAMPLES")
    print("=" * 60)
    
    # 32-bit value for SHA-1
    value_32 = 0x67452301  # SHA-1 initial hash value H0
    
    print(f"\nOriginal 32-bit value:")
    print(f"Hex: 0x{value_32:08X}")
    print(f"Binary: {value_32:032b}")
    
    # Rotate left by 5 (common in SHA-1)
    rotated_5 = left_rotate(value_32, 5)
    print(f"\nRotated left by 5 positions:")
    print(f"Hex: 0x{rotated_5:08X}")
    print(f"Binary: {rotated_5:032b}")
    
    # Rotate left by 30 (also used in SHA-1)
    rotated_30 = left_rotate(value_32, 30)
    print(f"\nRotated left by 30 positions:")
    print(f"Hex: 0x{rotated_30:08X}")
    print(f"Binary: {rotated_30:032b}")
    
    # Demonstrate with smaller value for clarity
    print("\n" + "-" * 60)
    print("Smaller Example for Clarity (8-bit):")
    print("-" * 60)
    
    small_val = 0b10110001  # 177
    print(f"\nOriginal: {small_val:08b} ({small_val})")
    
    for shift in [1, 2, 3, 5]:
        rotated = left_rotate(small_val, shift, 8)
        print(f"Rotate left by {shift}: {rotated:08b} ({rotated})")

# SHA-1 specific functions
def sha1_f(t, B, C, D):
    """
    SHA-1 logical functions used in rounds
    t: round number (0-79)
    B, C, D: 32-bit words
    """
    if 0 <= t <= 19:
        return (B & C) | ((~B & 0xFFFFFFFF) & D)
    elif 20 <= t <= 39:
        return B ^ C ^ D
    elif 40 <= t <= 59:
        return (B & C) | (B & D) | (C & D)
    elif 60 <= t <= 79:
        return B ^ C ^ D

def test_sha1_functions():
    print("\n" + "=" * 60)
    print("SHA-1 LOGICAL FUNCTIONS TEST")
    print("=" * 60)
    
    B = 0x12345678
    C = 0x9ABCDEF0
    D = 0x11111111
    
    print(f"\nTest values:")
    print(f"B = 0x{B:08X}")
    print(f"C = 0x{C:08X}")
    print(f"D = 0x{D:08X}")
    
    print(f"\nRound 0-19: f(B,C,D) = (B AND C) OR (NOT B AND D)")
    result = sha1_f(10, B, C, D)
    print(f"Result = 0x{result:08X}")
    
    print(f"\nRound 20-39: f(B,C,D) = B XOR C XOR D")
    result = sha1_f(25, B, C, D)
    print(f"Result = 0x{result:08X}")
    
    print(f"\nRound 40-59: f(B,C,D) = (B AND C) OR (B AND D) OR (C AND D)")
    result = sha1_f(45, B, C, D)
    print(f"Result = 0x{result:08X}")

if __name__ == "__main__":
    test_bitwise_operations()
    test_sha1_functions()