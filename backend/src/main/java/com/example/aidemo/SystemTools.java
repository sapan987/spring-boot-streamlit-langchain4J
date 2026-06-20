package com.example.aidemo;
import java.io.File;
import java.lang.management.ManagementFactory;
//import java.lang.management.OperatingSystemMXBean;
import com.sun.management.OperatingSystemMXBean;
import dev.langchain4j.agent.tool.Tool;
import org.springframework.stereotype.Component;

@Component
public class SystemTools {
	
	@Tool("Retrieves the current CPU usage percentage of the host server machine")
	public double getCpuUsage() {
		
		OperatingSystemMXBean osBean = (OperatingSystemMXBean)ManagementFactory.getOperatingSystemMXBean();
		double usage = osBean.getCpuLoad() * 100;
		return usage;
	}
	
	@Tool("Retrieves the available free disk space space in Gigabytes (GB) for a given folder path")
	public long getFreeDiskSpace(String path) {
		File file = new File(path);
		long freeSpaceBytes = file.getFreeSpace();
		return freeSpaceBytes / (1024 * 1024 * 1024);
	}
	
	 @Tool("Returns a test value")
	    public String ping() {
	        return "pong";
	    }

}
