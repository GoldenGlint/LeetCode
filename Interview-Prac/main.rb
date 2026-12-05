puts "Hello World!"

def add(a,b)
  return a+b
end

nums=[10,20,30]

for i in 0...5
  puts i
end

nums.each do |banana|
  puts "the number is #{banana+1}"
end

nums1=[1,2,4,6,5,432,5,3,2]

maximum=nums1[0]

nums1.each do |num|
  if(num>maximum)
    maximum=num
  end
end

puts "The max is #{maximum}"

result=add(9, 10)
puts result